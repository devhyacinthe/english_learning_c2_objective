from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.utils import timezone

from training import engine, practice
from training.content import placement
from training.content._helpers import VOICES
from training.models import LEVELS, Attempt, ItemStat, Profile


def every_block():
    yield from placement.CONTENT["listening"] + placement.CONTENT["reading"]
    for level in LEVELS:
        c = engine.level_content(level)
        for s in c["listening"] + c["reading"]:
            yield from s
        for e in c["exam"]:
            yield from e["listening"] + e["reading"]
        for skill in ("listening", "reading"):
            pool = practice.pool(level)[skill]
            yield from pool["blocks"].values()
            if skill == "listening":
                yield from pool["singles"].values()
            else:
                yield {"title": level, "qs": list(pool["singles"].values())}


class ContentTests(TestCase):
    def test_questions_are_well_formed(self):
        for block in every_block():
            for q in block["qs"]:
                text, *rest = q
                if isinstance(rest[0], list):
                    self.assertTrue(rest[0] and all(rest[0]), q)
                    self.assertIn("___", text)
                else:
                    self.assertGreaterEqual(len(rest), 3, q)
                    self.assertEqual(len(set(rest)), len(rest), q)
            for who, _ in block.get("script", []):
                self.assertIn(who, VOICES)

    def test_structure_per_level(self):
        for level in LEVELS:
            c = engine.level_content(level)
            versions = 6 if level in ("B1", "B2", "C1") else 4
            self.assertEqual([len(c[k]) for k in ("listening", "reading", "exam")], [versions] * 3)
            self.assertTrue(all(sum(len(b["qs"]) for b in s) == 8 for s in c["listening"]))
            self.assertTrue(all(sum(len(b["qs"]) for b in s) == 10 for s in c["reading"]))
            for e in c["exam"]:
                self.assertEqual(len(e["writing"]), 2)
                self.assertEqual([sum(len(b["qs"]) for b in e[k]) for k in ("listening", "reading")], [8, 10])
                for t in e["writing"]:
                    self.assertGreaterEqual(len(t["model"].split()), t["min"], (level, t["task"]))
            pool = practice.pool(level)
            self.assertGreaterEqual(len(pool["listening"]["singles"]), 20, level)
            self.assertGreaterEqual(len(pool["reading"]["singles"]), 30, level)

    def test_dictation_answer_rebuilds_sentence(self):
        for level in LEVELS:
            for d in practice.pool(level)["listening"]["singles"].values():
                text, (answer,) = d["qs"][0]
                self.assertEqual(text.replace("___", answer), d["script"][0][1])

    def test_question_keys_are_unique(self):
        """Deux questions de même clé partageraient leur statistique."""
        for level in LEVELS:
            for skill in ("listening", "reading"):
                keys = [practice.question_key(level, q)
                        for b in practice.pool(level)[skill]["blocks"].values() for q in b["qs"]]
                self.assertEqual(len(keys), len(set(keys)), (level, skill))

    def test_numeric_notes_are_heard(self):
        """Une réponse numérique en toutes lettres doit figurer dans l'audio."""
        for level in LEVELS:
            for b in practice.pool(level)["listening"]["blocks"].values():
                script = " ".join(line for _, line in b["script"]).lower()
                for q in b["qs"]:
                    if isinstance(q[1], list) and len(q[1]) == 2 and q[1][0].isdigit() and q[1][1].isalpha():
                        self.assertIn(q[1][1].lower(), script, q)

    def test_exam_audio_absent_from_practice(self):
        for level in LEVELS:
            names = {practice.audio_name(b["script"])
                     for b in practice.pool(level)["listening"]["blocks"].values()}
            for e in engine.level_content(level)["exam"]:
                self.assertFalse(names & {practice.audio_name(b["script"]) for b in e["listening"]})


class SignupTests(TestCase):
    data = {"username": "zoe", "password1": "vG7-orange-pluie", "password2": "vG7-orange-pluie"}

    @override_settings(SIGNUP_CODE="mandarine")
    def test_code_required_online(self):
        for extra in ({}, {"code": "faux"}):
            self.client.post("/inscription/", {**self.data, **extra})
            self.assertFalse(User.objects.exists())
        self.client.post("/inscription/", {**self.data, "code": "mandarine"})
        self.assertTrue(User.objects.exists())

    @override_settings(SIGNUP_OPEN=False)
    def test_closed_without_code(self):
        self.assertEqual(self.client.post("/inscription/", self.data).status_code, 403)
        self.assertFalse(User.objects.exists())

    def test_local_signup_without_code(self):
        self.client.post("/inscription/", self.data)
        self.assertTrue(User.objects.exists())


class JourneyTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("lea", password="x")
        self.client.force_login(self.user)

    def current(self):
        return Attempt.objects.get(user=self.user, finished_at__isnull=True)

    def play(self, right=True, url="/commencer/", data=None):
        self.client.post(url, data or {})
        a = self.current()
        self.assertEqual(self.client.get(f"/test/{a.pk}/").status_code, 200)
        b = engine.build(a)
        answers = {q["id"]: q["solution"] if right else "wrong"
                   for x in b["listening"] + b["reading"] for q in x["questions"]}
        self.client.post(f"/test/{a.pk}/terminer/", answers)
        self.assertEqual(self.client.get(f"/test/{a.pk}/resultat/").status_code, 200)
        a.refresh_from_db()
        return a

    def level(self):
        return Profile.objects.get(user=self.user).level

    def test_placement(self):
        self.play(right=False)
        self.assertEqual(self.level(), "A1")

    def test_full_journey_to_c2(self):
        Profile.objects.create(user=self.user, level="A1")
        for level in LEVELS:
            self.assertEqual([self.play().kind for _ in range(3)], ["listening", "reading", "exam"])
        p = Profile.objects.get(user=self.user)
        self.assertEqual((p.level, p.completed), ("C2", True))
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_failed_exams_go_through_every_version(self):
        Profile.objects.create(user=self.user, level="B1")
        titles = []
        for _ in range(7):
            self.play()
            self.play()
            titles.append(engine.build(self.play(right=False))["listening"][0]["title"])
        self.assertEqual(self.level(), "B1")
        self.assertEqual(len(set(titles[:6])), 6)
        self.assertEqual(titles[6], titles[0])

    def test_exam_due_three_days_after_previous(self):
        p = Profile.objects.create(user=self.user, level="B1")
        when = timezone.now() - timedelta(days=1)
        Attempt.objects.create(user=self.user, kind="exam", level="B1", finished_at=when, total=10)
        self.assertEqual(engine.plan(self.user, p)["due"], timezone.localdate(when) + timedelta(days=3))

    def test_practice_brings_back_mistakes_and_varies(self):
        Profile.objects.create(user=self.user, level="B1")
        for kind in ("drill_l", "drill_r"):
            url = f"/entrainement/{kind}/"
            a = self.play(False, url, {"level": "B1"})
            wrong = ItemStat.objects.filter(wrong=True, skill=Attempt.DRILLS[kind]).count()
            self.assertGreater(wrong, 10)
            b = self.play(True, url, {"level": "A2"})
            c = self.play(True, url, {"level": "B1"})
            self.assertTrue(set(a.items["singles"]) & set(c.items["singles"]))
            self.assertTrue(set(c.items["singles"]) - set(a.items["singles"]))
            self.assertLess(ItemStat.objects.filter(wrong=True, skill=Attempt.DRILLS[kind]).count(), wrong)
        self.assertEqual(self.level(), "B1")

    def test_practice_refuses_locked_level(self):
        Profile.objects.create(user=self.user, level="A2")
        self.assertEqual(self.client.post("/entrainement/drill_l/", {"level": "C1"}).status_code, 400)

    def test_privacy_and_no_leaked_answers(self):
        Profile.objects.create(user=self.user, level="A1")
        self.client.post("/commencer/")
        a = self.current()
        html = self.client.get(f"/test/{a.pk}/").content.decode()
        self.assertNotIn("Transcription", html)
        self.client.force_login(User.objects.create_user("max", password="x"))
        self.assertEqual(self.client.get(f"/test/{a.pk}/").status_code, 404)
