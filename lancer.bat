@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  python -m venv .venv
  .venv\Scripts\python -m pip install -r requirements.txt
)
.venv\Scripts\python manage.py migrate -v 0
start "" http://localhost:8000
.venv\Scripts\python manage.py runserver localhost:8000
