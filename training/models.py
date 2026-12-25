from django.conf import settings
from django.db import models
from django.utils import timezone

LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # Vide tant que le test de positionnement n'est pas terminé.
    level = models.CharField(max_length=2, blank=True, choices=[(x, x) for x in LEVELS])
    completed = models.BooleanField(default=False)  # C2 validé


class Attempt(models.Model):
    PLACEMENT, LISTENING, READING, EXAM = "placement", "listening", "reading", "exam"
    DRILL_L, DRILL_R = "drill_l", "drill_r"
    KINDS = [
        (PLACEMENT, "Test de positionnement"),
        (LISTENING, "Session listening"),
        (READING, "Session reading"),
        (EXAM, "Examen complet"),
        (DRILL_L, "Entraînement listening"),
        (DRILL_R, "Entraînement reading"),
    ]
    DRILLS = {DRILL_L: "listening", DRILL_R: "reading"}
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    kind = models.CharField(max_length=10, choices=KINDS)
    level = models.CharField(max_length=2, blank=True)
    number = models.PositiveSmallIntegerField(default=0)  # version du contenu
    items = models.JSONField(default=dict, blank=True)  # exercices tirés pour un entraînement
    answers = models.JSONField(default=dict)
    self_marks = models.JSONField(default=dict)
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    listening = models.PositiveSmallIntegerField(null=True)
    reading = models.PositiveSmallIntegerField(null=True)
    total = models.PositiveSmallIntegerField(null=True)
    passed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-started_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user"],
                condition=models.Q(finished_at__isnull=True),
                name="one_open_attempt_per_user",
            )
        ]


class ItemStat(models.Model):
    """Dernier résultat d'un candidat sur une question de la réserve."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    level = models.CharField(max_length=2)
    skill = models.CharField(max_length=10)
    key = models.CharField(max_length=14)
    wrong = models.BooleanField(default=False)
    seen = models.PositiveIntegerField(default=0)
    last = models.DateTimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "level", "key"], name="one_stat_per_item")
        ]


class Recording(models.Model):
    attempt = models.ForeignKey(Attempt, on_delete=models.CASCADE)
    item = models.CharField(max_length=10)
    file = models.FileField(upload_to="speaking/")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["attempt", "item"], name="one_recording_per_item")
        ]
