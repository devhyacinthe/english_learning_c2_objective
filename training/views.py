from django import forms
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import IntegrityError, transaction
from django.http import FileResponse, HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.crypto import constant_time_compare
from django.views.decorators.http import require_POST

from . import engine, practice
from .models import LEVELS, Attempt, ItemStat, Profile, Recording

CRITERIA = {
    "writing": ["Consigne respectée", "Organisation", "Vocabulaire", "Grammaire et orthographe"],
    "speaking": ["Réponse au sujet", "Aisance et rythme", "Prononciation", "Grammaire et vocabulaire"],
}
MAX_RECORDING = 5 * 1024 * 1024


class SignupForm(UserCreationForm):
    code = forms.CharField(label="Code d'invitation", max_length=100)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not settings.SIGNUP_CODE:
            del self.fields["code"]

    def clean_code(self):
        if not constant_time_compare(self.cleaned_data["code"], settings.SIGNUP_CODE):
            raise forms.ValidationError("Code d'invitation incorrect.")


def signup(request):
    if not settings.SIGNUP_OPEN:
        return render(request, "registration/signup.html", {"closed": True}, status=403)
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "registration/signup.html", {"form": form})


def get_profile(user):
    return Profile.objects.get_or_create(user=user)[0]


@login_required
def home(request):
    profile = get_profile(request.user)
    attempts = Attempt.objects.filter(user=request.user)
    open_attempt = attempts.filter(finished_at__isnull=True).first()
    reached = LEVELS.index(profile.level) if profile.level else -1
    return render(request, "training/home.html", {
        "profile": profile,
        "plan": engine.plan(request.user, profile),
        "open": open_attempt,
        "drill_levels": LEVELS[:reached + 1][::-1],
        "to_review": ItemStat.objects.filter(user=request.user, wrong=True).count(),
        "answered": ItemStat.objects.filter(user=request.user).count(),
        "history": attempts.filter(finished_at__isnull=False).order_by("-finished_at")[:30],
        "levels": [{"name": lv, "done": i < reached or profile.completed, "current": i == reached}
                   for i, lv in enumerate(LEVELS)],
    })


@login_required
@require_POST
def start(request):
    """Démarre l'étape prévue par le parcours : le client ne choisit ni le type ni le niveau."""
    if not Attempt.objects.filter(user=request.user, finished_at__isnull=True).exists():
        profile = get_profile(request.user)
        plan = engine.plan(request.user, profile)
        try:
            with transaction.atomic():
                Attempt.objects.create(user=request.user, kind=plan["next"],
                                       level=profile.level, number=plan["number"])
        except IntegrityError:
            pass  # double clic : la tentative ouverte est reprise
    return redirect("take", Attempt.objects.get(user=request.user, finished_at__isnull=True).pk)


@login_required
@require_POST
def drill(request, kind):
    """Série d'entraînement, au niveau en cours ou à un niveau déjà validé."""
    level, profile = request.POST.get("level"), get_profile(request.user)
    allowed = LEVELS[:LEVELS.index(profile.level) + 1] if profile.level else []
    if kind not in Attempt.DRILLS or level not in allowed:
        return HttpResponseBadRequest()
    if not Attempt.objects.filter(user=request.user, finished_at__isnull=True).exists():
        try:
            with transaction.atomic():
                Attempt.objects.create(
                    user=request.user, kind=kind, level=level,
                    items=practice.choose(request.user, level, Attempt.DRILLS[kind]))
        except IntegrityError:
            pass
    return redirect("take", Attempt.objects.get(user=request.user, finished_at__isnull=True).pk)


@login_required
@require_POST
def abandon(request, pk):
    own(request, pk, finished_at__isnull=True, kind__in=list(Attempt.DRILLS)).delete()
    return redirect("home")


def own(request, pk, **extra):
    return get_object_or_404(Attempt, pk=pk, user=request.user, **extra)


@login_required
def take(request, pk):
    attempt = own(request, pk)
    if attempt.finished_at:
        return redirect("result", pk)
    blocks = engine.build(attempt)
    for block in blocks["listening"] + blocks["reading"]:
        for q in block["questions"]:
            q["value"] = attempt.answers.get(q["id"], "")
    writing = [{**t, "id": f"w{i}", "value": attempt.answers.get(f"w{i}", "")}
               for i, t in enumerate(blocks["writing"])]
    return render(request, "training/take.html", {
        "attempt": attempt, "blocks": blocks, "writing": writing,
        "is_drill": attempt.kind in Attempt.DRILLS,
        "plays": 3 if attempt.kind in Attempt.DRILLS or attempt.level in ("A1", "A2") else 2,
        "recorded": set(attempt.recording_set.values_list("item", flat=True)),
    })


def store_answers(attempt, data):
    blocks = engine.build(attempt)
    limits = {q["id"]: 300 for b in blocks["listening"] + blocks["reading"] for q in b["questions"]}
    limits.update({f"w{i}": 20000 for i in range(len(blocks["writing"]))})
    attempt.answers = {k: str(data.get(k, ""))[:n] for k, n in limits.items() if data.get(k)}


@login_required
@require_POST
def save(request, pk):
    attempt = own(request, pk, finished_at__isnull=True)
    store_answers(attempt, request.POST)
    attempt.save(update_fields=["answers"])
    return JsonResponse({"ok": True})


@login_required
@require_POST
def submit(request, pk):
    with transaction.atomic():
        attempt = own(request, pk)
        if not attempt.finished_at:
            store_answers(attempt, request.POST)
            engine.finish(attempt, get_profile(request.user))
    return redirect("result", pk)


@login_required
@require_POST
def record(request, pk, item):
    attempt = own(request, pk, finished_at__isnull=True)
    upload = request.FILES.get("audio")
    if item not in {s["id"] for s in engine.build(attempt)["speaking"]} or not upload:
        return HttpResponseBadRequest()
    if upload.size > MAX_RECORDING:
        return HttpResponseBadRequest("Enregistrement trop long")
    old = Recording.objects.filter(attempt=attempt, item=item).first()
    if old:
        old.file.delete(save=False)
        old.delete()
    upload.name = f"{attempt.pk}-{item}.webm"
    Recording.objects.create(attempt=attempt, item=item, file=upload)
    return JsonResponse({"ok": True})


@login_required
def recording(request, pk, item):
    rec = get_object_or_404(Recording, attempt__pk=pk, attempt__user=request.user, item=item)
    return FileResponse(rec.file.open("rb"), content_type="audio/webm")


@login_required
def result(request, pk):
    attempt = own(request, pk)
    if not attempt.finished_at:
        return redirect("take", pk)
    blocks = engine.build(attempt)
    if request.method == "POST":
        marks = {}
        for skill, names in CRITERIA.items():
            if blocks[skill]:
                marks[skill] = [min(5, max(0, int(v))) if (v := request.POST.get(f"{skill}{i}", "")).isdigit()
                                else 0 for i in range(len(names))]
        attempt.self_marks = marks
        attempt.save(update_fields=["self_marks"])
        return redirect("result", pk)
    for block in blocks["listening"] + blocks["reading"]:
        for q in block["questions"]:
            q["given"] = attempt.answers.get(q["id"], "")
            q["ok"] = engine.is_correct(q, q["given"])
    recorded = set(attempt.recording_set.values_list("item", flat=True))
    writing = [{**t, "answer": attempt.answers.get(f"w{i}", ""),
                "words": len(attempt.answers.get(f"w{i}", "").split())}
               for i, t in enumerate(blocks["writing"])]
    grids = []
    for skill, names in CRITERIA.items():
        if blocks[skill]:
            marks = attempt.self_marks.get(skill)
            grids.append({"skill": skill, "score": sum(marks) * 5 if marks else None,
                          "rows": [{"field": f"{skill}{i}", "name": n, "value": marks[i] if marks else None}
                                   for i, n in enumerate(names)]})
    return render(request, "training/result.html", {
        "attempt": attempt, "blocks": blocks, "writing": writing, "grids": grids,
        "recorded": recorded, "marks_range": range(6), "profile": get_profile(request.user),
    })
