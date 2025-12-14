# Jeopardy English Game

A full-stack Jeopardy-style game for university English lessons, built with:

- **Backend**: Django + Django REST Framework
- **Frontend**: HTML, CSS, vanilla JavaScript
- **Features**:
  - Multiple English levels (Beginner to Advanced)
  - Football-themed levels
  - Admin panel to manage questions
  - Score tracking, reset game, responsive design

## How to Run

1. Create virtual environment: `python -m venv venv`
2. Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Load data: `python manage.py loaddata beginner_elementary.json` (and other fixtures)
6. Create superuser: `python manage.py createsuperuser`
7. Run server: `python manage.py runserver`
8. Open http://127.0.0.1:8000/

Enjoy learning English through Jeopardy!