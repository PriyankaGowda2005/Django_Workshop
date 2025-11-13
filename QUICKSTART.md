# 🚀 Quick Start Guide

Get the Django Fundamentals Workshop running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip (comes with Python)

## Setup Steps

### 1. Navigate to Project
```bash
cd django_fundamentals_workshop
```

### 2. Create Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Django
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. (Optional) Create Superuser
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 6. Run Development Server
```bash
python manage.py runserver
```

### 7. Open Browser
Navigate to: **http://127.0.0.1:8000/**

## Explore the Examples

- **Home:** http://127.0.0.1:8000/
- **Django Version:** http://127.0.0.1:8000/intro/version/
- **Hello Django:** http://127.0.0.1:8000/intro/hello/
- **MVT Demo:** http://127.0.0.1:8000/mvt-demo/
- **Views & URLs:** http://127.0.0.1:8000/views-urls/
- **Models Demo:** http://127.0.0.1:8000/models-demo/
- **Admin Panel:** http://127.0.0.1:8000/admin/

## Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'django'`
- **Solution:** Make sure virtual environment is activated and Django is installed

**Issue:** `No such table: models_demo_student`
- **Solution:** Run `python manage.py migrate`

**Issue:** Template not found
- **Solution:** Check that templates are in `templates/` directory

## Next Steps

1. Read the comprehensive **README.md** for detailed explanations
2. Try modifying the examples
3. Complete the exercises at the end of README.md
4. Experiment with creating your own models and views

Happy learning! 🎓

