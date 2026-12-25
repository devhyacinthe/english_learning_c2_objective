"""Génère les MP3 manquants avec edge-tts (service en ligne de Microsoft)."""
import asyncio

import edge_tts
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from training import practice
from training.content import placement
from training.content._helpers import VOICES
from training.engine import level_content
from training.models import LEVELS

RATES = {"A1": "-25%", "A2": "-15%", "B1": "-6%", "B2": "+0%", "C1": "+4%", "C2": "+8%"}


def all_scripts():
    """{nom du fichier: (script, vitesse)}"""
    scripts = {}
    for block in placement.CONTENT["listening"]:
        scripts[practice.audio_name(block["script"])] = (block["script"], RATES[block["level"]])
    for level in LEVELS:
        pool = practice.pool(level)["listening"]
        blocks = [*pool["blocks"].values(), *pool["singles"].values()]
        blocks += [b for exam in level_content(level)["exam"] for b in exam["listening"]]
        for block in blocks:
            scripts[practice.audio_name(block["script"])] = (block["script"], RATES[level])
    return scripts


class Command(BaseCommand):
    help = "Génère les audios manquants. Relancer la commande reprend où elle s'est arrêtée."

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int, help="Nombre maximal de fichiers à générer")

    def handle(self, *args, **options):
        folder = settings.BASE_DIR / "training/static/training/audio"
        folder.mkdir(parents=True, exist_ok=True)
        todo = [(n, s) for n, s in all_scripts().items() if not (folder / n).exists()]
        todo = todo[:options["limit"]]
        failed = asyncio.run(self.run(folder, todo))
        self.stdout.write(f"{len(todo) - len(failed)} audios générés, {len(failed)} échecs")
        if failed:
            raise CommandError(f"Relancez la commande. Première erreur : {failed[0]}")

    async def run(self, folder, todo):
        gate, failed = asyncio.Semaphore(6), []

        async def speak(name, script, rate):
            async with gate:
                for attempt in range(3):
                    try:
                        sound = b""
                        for who, line in script:
                            async for chunk in edge_tts.Communicate(line, VOICES[who], rate=rate).stream():
                                if chunk["type"] == "audio":
                                    sound += chunk["data"]
                        # Écriture en deux temps : jamais de fichier incomplet sous le nom final.
                        part = folder / f"{name}.part"
                        part.write_bytes(sound)
                        part.replace(folder / name)
                        return
                    except Exception as error:
                        if attempt == 2:
                            failed.append(f"{name} : {error}")
                        await asyncio.sleep(2 * (attempt + 1))

        await asyncio.gather(*(speak(n, s, r) for n, (s, r) in todo))
        return failed
