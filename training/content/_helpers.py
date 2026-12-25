"""Format des exercices.

Question à choix : ("énoncé", "BONNE réponse", "fausse", "fausse") ; l'ordre est mélangé à l'affichage.
Question à trou : ("énoncé ___", ["réponse", "variante acceptée"]).
Les prénoms des scripts déterminent la voix (voir VOICES).
"""
VOICES = {
    "Anna": "en-GB-HollieNeural", "Tom": "en-GB-OliverNeural",
    "Grace": "en-US-JennyNeural", "Jack": "en-US-GuyNeural",
    "Priya": "en-IN-NeerjaNeural", "Liam": "en-AU-WilliamMultilingualNeural",
}


def L(title, script, *qs):
    return {"title": title, "script": script, "qs": list(qs)}


def R(title, text, *qs):
    return {"title": title, "text": text, "qs": list(qs)}


def G(*qs):
    return {"title": "Complete the sentences", "text": "", "qs": list(qs)}


def W(title, minimum, task, model):
    return {"title": title, "min": minimum, "task": task, "model": model}


def chart(title, unit, data, task):
    return {"title": title, "unit": unit, "data": data, "max": max(v for _, v in data), "task": task}


def TF(statement, answer):
    """Vrai / faux / non précisé : answer vaut "True", "False" ou "Not given"."""
    choices = ["True", "False", "Not given"]
    choices.remove(answer)
    return (f"True, false or not given? {statement}", answer, *choices)


def NOTE(text, *accepted):
    """Prise de notes : un mot ou un nombre à relever."""
    return (f"Complete the note: {text}", list(accepted))


def FORM(base, sentence, *accepted):
    return (f"({base}) {sentence}", list(accepted))


def SAME(sentence, right, *wrong):
    return (f"Which sentence has the same meaning? “{sentence}”", right, *wrong)


def FIX(sentence, right, *wrong):
    return (f"Correct the mistake: “{sentence}”", right, *wrong)


def WORD(definition, right, *wrong):
    return (f"Which word matches? {definition}", right, *wrong)


def EXAM(listening, reading, writing, interview, read, talk, graph, discuss):
    return {"listening": listening, "reading": reading, "writing": writing,
            "speaking": {"interview": interview, "read": read, "talk": talk, "chart": graph, "discuss": discuss}}
