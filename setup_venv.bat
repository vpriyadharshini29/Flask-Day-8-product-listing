\
@echo off
py -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
set FLASK_APP=app.py
set FLASK_ENV=development
flask run -p 5000
