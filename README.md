# Objectif C2 : entraînement au Linguaskill Business

Double-cliquez sur `lancer.bat`. L'application s'ouvre sur http://localhost:8000. Chaque personne crée son compte.

Pour la mettre en ligne, suivez `DEPLOIEMENT.md`.

## Parcours

1. Un test de positionnement (24 questions) fixe le niveau de départ.
2. Cycle de 3 jours : session listening, session reading, puis examen complet.
3. Niveau validé avec 70 % au total et au moins 50 % en listening et en reading.
4. Writing et speaking : auto-évaluation avec grille et réponses modèles pour l'écrit, hors total.

L'entraînement listening et reading est illimité, au niveau en cours et aux niveaux validés. Les questions ratées reviennent.

## Ajouter des exercices

- `training/content/bank_XX.py` : réserve de l'entraînement illimité.
- `training/content/more_XX.py` : audios et textes supplémentaires de cette réserve.
- `training/content/xx.py` : sessions et examens du parcours.
- `training/content/sessions_XX.py` : sessions supplémentaires du parcours (6 versions au total en B1, B2 et C1, 4 ailleurs, comme les examens).
- `training/content/exams_XX.py` : examens supplémentaires (6 au total en B1, B2 et C1, 4 ailleurs).
- `training/content/_helpers.py` : format des questions et liste des voix.

Après l'ajout ou la modification d'un audio :

    .venv\Scripts\python -m pip install -r requirements-audio.txt
    .venv\Scripts\python manage.py build_audio

Cette commande envoie le texte des audios au service vocal de Microsoft. Le reste fonctionne hors ligne.

## Vérifier

    .venv\Scripts\python manage.py test --parallel 4

Vos données sont dans `db.sqlite3` et `media/` : copiez-les pour les sauvegarder.
