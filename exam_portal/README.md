# University Exam Form Portal (Django)

## Project Structure
```
exam_portal/
├── manage.py
├── requirements.txt
├── db.sqlite3               # auto-created after migrate
├── exam_portal/             # project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── student/                 # main app
    ├── __init__.py
    ├── admin.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   └── __init__.py
    └── templates/student/
        ├── login.html
        ├── dashboard.html
        ├── exam_form.html
        └── success.html
```

## Setup & Run
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Usage
1. Create superuser via `createsuperuser`
2. Visit http://127.0.0.1:8000/login/
3. Login → Dashboard → Fill Exam Form → Submit
