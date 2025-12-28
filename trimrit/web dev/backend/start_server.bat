@echo off
cd /d "G:\trimrit\web dev\backend"
call .\.venv\Scripts\activate
python manage.py runserver 9000
pause
