"""Séries d'entraînement illimitées : réserve d'exercices, dictées et reprise des erreurs."""
import hashlib
import random
import re
from functools import lru_cache
from importlib import import_module

from django.db.models import F
from django.utils import timezone

from .models import ItemStat

# Nombre de mots masqués dans une dictée
GAP_WORDS = {"A1": 2, "A2": 3, "B1": 3, "B2": 4, "C1": 5, "C2": 6}
SINGLES = {"listening": 10, "reading": 15}
# Un nombre peut s'écrire en chiffres ou en lettres : on ne le masque jamais.
NUMBERS = set("""zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen
fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred
thousand half quarter first second third fourth fifth sixth seventh eighth ninth tenth twelfth thirtieth
nineteenth twentieth""".split())


def digest(*parts):
    return hashlib.sha1("|".join(map(str, parts)).encode()).hexdigest()[:14]


def audio_name(script):
    return digest(*[f"{who}:{line}" for who, line in script]) + ".mp3"


def question_key(level, raw):
    solution = raw[1][0] if isinstance(raw[1], list) else raw[1]
    return digest(level, raw[0], solution)


def dictations(level, blocks):
    """Une dictée par phrase assez longue : un groupe de mots consécutifs à retrouver."""
    for block in blocks:
        for speaker, line in block["script"]:
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                words = sentence.split()
                size = GAP_WORDS[level]
                if not size + 3 <= len(words) <= 24:
                    continue
                starts = [
                    i for i in range(1, len(words) - size + 1)
                    if all(re.fullmatch(r"[a-z][a-z'-]*", w.rstrip(".,!?;:"))
                           and w.rstrip(".,!?;:") not in NUMBERS for w in words[i:i + size])
                    and not any(w[-1] in ".,!?;:" for w in words[i:i + size - 1])
                ]
                if not starts:
                    continue
                i = random.Random(sentence).choice(starts)
                last = words[i + size - 1]
                answer = " ".join(words[i:i + size]).rstrip(".,!?;:")
                tail = last[len(last.rstrip(".,!?;:")):]
                text = " ".join(words[:i] + ["___" + tail] + words[i + size:])
                yield {"title": f"Dictation: write the {size} missing words",
                       "script": [(speaker, sentence)], "qs": [(text, [answer])]}


@lru_cache
def pool(level):
    """Réserve d'un niveau. Les examens en sont exclus pour rester inédits."""
    path = import_module(f"training.content.{level.lower()}").CONTENT
    bank = import_module(f"training.content.bank_{level.lower()}").CONTENT
    more = import_module(f"training.content.more_{level.lower()}").CONTENT
    sessions = import_module(f"training.content.sessions_{level.lower()}")
    audios = [b for s in path["listening"] + sessions.LISTENING for b in s] + bank["listening"] + more["listening"]
    texts = [b for s in path["reading"] + sessions.READING for b in s]
    singles = [q for b in texts if not b["text"] for q in b["qs"]] + bank["singles"]
    return {
        "listening": {
            "blocks": {digest(level, b["title"], b["script"]): b for b in audios},
            "singles": {question_key(level, d["qs"][0]): d for d in dictations(level, audios)},
        },
        "reading": {
            "blocks": {digest(level, b["title"], b["text"]): b
                       for b in [t for t in texts if t["text"]] + bank["reading"] + more["reading"]},
            "singles": {question_key(level, q): q for q in singles},
        },
    }


def choose(user, level, skill):
    """Ratés d'abord (la moitié au plus), puis inédits, puis les plus anciens."""
    stats = {s.key: s for s in ItemStat.objects.filter(user=user, level=level)}
    data = pool(level)[skill]
    epoch = timezone.now()

    def age(key):
        return stats[key].last if key in stats else epoch

    keys = list(data["singles"])
    random.shuffle(keys)
    wrong = sorted((k for k in keys if k in stats and stats[k].wrong), key=age)
    fresh = [k for k in keys if k not in stats]
    old = sorted((k for k in keys if k in stats and not stats[k].wrong), key=age)
    count = SINGLES[skill]
    picked = wrong[:count // 2] + fresh
    picked = (picked + [k for k in wrong + old if k not in picked])[:count]
    random.shuffle(picked)

    def block_rank(key):
        ks = [question_key(level, q) for q in data["blocks"][key]["qs"]]
        seen = [stats[k] for k in ks if k in stats]
        if not seen:
            return (0, 0)
        # Un bloc raté passe avant un bloc réussi ; à égalité, le plus ancien d'abord.
        return (1 if any(s.wrong for s in seen) else 2, max(s.last for s in seen).timestamp())

    blocks = list(data["blocks"])
    random.shuffle(blocks)
    return {"block": min(blocks, key=block_rank), "singles": picked}


def drill_blocks(level, skill, items):
    """Reconstruit une série. Un exercice retiré du contenu entre-temps est ignoré."""
    data = pool(level)[skill]
    blocks = [data["blocks"][items["block"]]] if items["block"] in data["blocks"] else []
    singles = [data["singles"][k] for k in items["singles"] if k in data["singles"]]
    if skill == "listening":
        return blocks + singles
    return blocks + [{"title": "Grammar and vocabulary", "text": "", "qs": singles}]


def remember(attempt, results):
    """results : [(compétence, clé, juste)]"""
    for skill, key, ok in results:
        ItemStat.objects.update_or_create(
            user=attempt.user, level=attempt.level, key=key,
            defaults={"skill": skill, "wrong": not ok, "last": timezone.now()},
        )
        ItemStat.objects.filter(user=attempt.user, level=attempt.level, key=key).update(
            seen=F("seen") + 1)
