"""Contenu, notation et progression. Aucune dépendance aux vues."""
import random
from datetime import timedelta
from functools import lru_cache
from importlib import import_module

from django.utils import timezone

from . import practice
from .models import LEVELS, Attempt

EXAM_EVERY = timedelta(days=3)
PASS_TOTAL, PASS_SKILL = 70, 50


@lru_cache
def level_content(level):
    data = import_module(f"training.content.{level.lower()}").CONTENT
    exams = import_module(f"training.content.exams_{level.lower()}").EXAMS
    more = import_module(f"training.content.sessions_{level.lower()}")
    return {"listening": data["listening"] + more.LISTENING, "reading": data["reading"] + more.READING,
            "exam": data["exam"] + exams}


def content(kind, level, number):
    """Renvoie {'listening': [...], 'reading': [...], 'writing': [...], 'speaking': {...}}."""
    if kind == Attempt.PLACEMENT:
        return import_module("training.content.placement").CONTENT
    versions = level_content(level)[kind]
    data = versions[number % len(versions)]
    return data if kind == Attempt.EXAM else {kind: data}


def _question(raw, qid, seed):
    """Question à choix : (énoncé, bonne réponse, autres...). À trou : (énoncé, [réponses])."""
    text, *rest = raw
    if isinstance(rest[0], list):
        return {"id": qid, "text": text, "accepted": rest[0], "solution": rest[0][0]}
    options = list(rest)
    random.Random(f"{seed}:{qid}").shuffle(options)
    return {"id": qid, "text": text, "options": options, "solution": rest[0]}


def build(attempt):
    """Prépare les blocs listening et reading, avec un ordre de réponses stable par tentative."""
    if attempt.kind in Attempt.DRILLS:
        skill = Attempt.DRILLS[attempt.kind]
        data = {skill: practice.drill_blocks(attempt.level, skill, attempt.items)}
    else:
        data = content(attempt.kind, attempt.level, attempt.number)
    blocks = {}
    for skill in ("listening", "reading"):
        blocks[skill] = [
            {
                **block,
                "audio": practice.audio_name(block["script"]) if skill == "listening" else None,
                "questions": [
                    {**_question(q, f"{skill[0]}{i}-{j}", attempt.pk),
                     "key": practice.question_key(attempt.level, q)}
                    for j, q in enumerate(block["qs"])
                ],
            }
            for i, block in enumerate(data.get(skill, []))
        ]
    return {**blocks, "writing": data.get("writing", []), "speaking": speaking_items(data)}


def speaking_items(data):
    s = data.get("speaking")
    if not s:
        return []
    items = [
        {"part": "Interview", "prompt": q, "seconds": 20, "prep": 0} for q in s["interview"]
    ] + [{"part": "Lecture à voix haute", "prompt": q, "seconds": 15, "prep": 5} for q in s["read"]]
    items.append({"part": "Présentation", "prompt": s["talk"], "seconds": 60, "prep": 40})
    items.append({"part": "Décrire un graphique", "prompt": s["chart"]["task"],
                  "chart": s["chart"], "seconds": 60, "prep": 40})
    items += [{"part": "Échange sur un thème", "prompt": q, "seconds": 20, "prep": 5}
              for q in s["discuss"]]
    return [{**it, "id": f"s{i}"} for i, it in enumerate(items)]


def normalize(value):
    value = str(value or "").lower().replace("’", "'").replace("-", " ")
    return " ".join("".join(c for c in value if c not in '.,!?;:"').split())


def is_correct(question, answer):
    if "accepted" in question:
        return normalize(answer) in {normalize(a) for a in question["accepted"]}
    return answer == question["solution"]


def percent(questions, answers):
    if not questions:
        return None
    good = sum(is_correct(q, answers.get(q["id"])) for q in questions)
    return round(100 * good / len(questions))


def grade(attempt):
    blocks = build(attempt)
    marks = {}
    for skill in ("listening", "reading"):
        marks[skill] = percent(
            [q for b in blocks[skill] for q in b["questions"]], attempt.answers)
    present = [m for m in marks.values() if m is not None]
    attempt.listening, attempt.reading = marks["listening"], marks["reading"]
    attempt.total = round(sum(present) / len(present))
    attempt.passed = attempt.total >= PASS_TOTAL and min(present) >= PASS_SKILL


def placement_level(attempt):
    """Premier niveau où moins de 3 réponses sur 4 sont justes."""
    good = dict.fromkeys(LEVELS, 0)
    blocks = build(attempt)
    for block in blocks["listening"] + blocks["reading"]:
        good[block["level"]] += sum(
            is_correct(q, attempt.answers.get(q["id"])) for q in block["questions"])
    return next((lv for lv in LEVELS if good[lv] < 3), "C2")


def finish(attempt, profile):
    grade(attempt)
    attempt.finished_at = timezone.now()
    attempt.save()
    if attempt.kind not in (Attempt.PLACEMENT, Attempt.EXAM):
        blocks = build(attempt)
        practice.remember(attempt, [
            (skill, q["key"], is_correct(q, attempt.answers.get(q["id"])))
            for skill in ("listening", "reading") for b in blocks[skill] for q in b["questions"]])
    if attempt.kind == Attempt.PLACEMENT:
        profile.level = placement_level(attempt)
        profile.save()
    elif attempt.kind == Attempt.EXAM and attempt.passed and attempt.level == profile.level:
        i = LEVELS.index(profile.level)
        if i + 1 < len(LEVELS):
            profile.level = LEVELS[i + 1]
        else:
            profile.completed = True
        profile.save()


def plan(user, profile):
    """Cycle courant : listening, reading, puis examen, 3 jours après l'examen précédent."""
    done = Attempt.objects.filter(user=user, finished_at__isnull=False)
    if not profile.level:
        return {"steps": [], "next": Attempt.PLACEMENT, "number": 0, "due": None}
    last = done.filter(kind__in=[Attempt.EXAM, Attempt.PLACEMENT]).order_by("-finished_at").first()
    start = last.finished_at if last else user.date_joined
    number = done.filter(kind=Attempt.EXAM, level=profile.level).count()
    since = done.filter(level=profile.level, finished_at__gt=start)
    steps, nxt = [], None
    for day, kind in enumerate([Attempt.LISTENING, Attempt.READING, Attempt.EXAM], 1):
        ok = kind != Attempt.EXAM and since.filter(kind=kind).exists()
        if not ok and nxt is None:
            nxt = kind
        steps.append({"kind": kind, "label": dict(Attempt.KINDS)[kind], "done": ok,
                      "current": nxt == kind, "date": timezone.localdate(start) + timedelta(days=day)})
    due = timezone.localdate(start) + EXAM_EVERY
    return {"steps": steps, "next": nxt, "number": number, "due": due,
            "late": timezone.localdate() > due}
