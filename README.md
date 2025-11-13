# 🎓 Django Fundamentals Workshop - Day 1

**Complete Beginner-Friendly Teaching Guide**

This repository contains a comprehensive Django teaching project designed for final-year engineering students. Each concept is explained with code examples, diagrams, and hands-on exercises.

---

## 📋 Table of Contents

1. [🕘 9:00 AM - Introduction to Django](#9-introduction-to-django)
2. [🕥 10:00 AM - MVT/MVC Architecture](#10-mvtmvc-architecture)
3. [☕ Break: 10:30 AM - 10:45 AM](#break)
4. [🕥 10:45 AM - Django Setup](#1045-django-setup)
5. [🕦 11:30 AM - Views & URLs](#1130-views--urls)
6. [🍱 Lunch: 1:00 PM - 2:00 PM](#lunch)
7. [🕑 2:00 PM - Models](#200-models)
8. [📝 Exercises & Quiz](#exercises--quiz)

---

## 🕘 9:00 AM - Introduction to Django

### What is Django?

**Django** is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It's built by experienced developers and takes care of much of the hassle of web development.

### Why Use Django?

1. **Rapid Development**: Build web applications quickly
2. **Batteries Included**: Many features built-in (admin, authentication, etc.)
3. **Security**: Built-in protection against common vulnerabilities
4. **Scalability**: Handles high traffic and large applications
5. **Community**: Large, active community and extensive documentation

### Key Django Features

- **Object-Relational Mapping (ORM)**: Work with databases using Python code
- **Admin Interface**: Automatic admin panel for data management
- **URL Routing**: Clean URL patterns
- **Template System**: Powerful templating engine
- **Form Handling**: Easy form processing and validation
- **Authentication**: User authentication system built-in
- **Internationalization**: Multi-language support

### Mini Example 1: Check Django Version

**Code:**
```python
# In Python shell or a view
import django
print(django.get_version())
```

**Output:**
```
5.1.2
```

**Try it:**
- Visit: `http://127.0.0.1:8000/intro/version/`
- See the live example in the project

### Mini Example 2: Hello Django!

**Code (`intro/views.py`):**
```python
from django.http import HttpResponse

def hello_django(request):
    return HttpResponse("Hello, Django! 👋")
```

**URL Configuration (`intro/urls.py`):**
```python
from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_django, name='hello_django'),
]
```

**Try it:**
- Visit: `http://127.0.0.1:8000/intro/hello/`

**What happens:**
1. User visits `/intro/hello/`
2. Django URL router matches the pattern
3. Calls `hello_django` view function
4. View returns `HttpResponse`
5. Browser displays "Hello, Django! 👋"

---

## 🕥 10:00 AM - MVT/MVC Architecture

### MVC vs MVT Pattern

**MVC (Model-View-Controller):**
- **Model**: Data structure and business logic
- **View**: User interface (what user sees)
- **Controller**: Handles user input and coordinates Model and View

**MVT (Model-View-Template) - Django's Pattern:**
- **Model**: Data structure and database (same as MVC)
- **View**: Business logic and request handling (similar to Controller)
- **Template**: User interface/HTML (similar to View in MVC)

### Comparison Table

| Component | MVC | MVT |
|-----------|-----|-----|
| Data & Logic | Model | Model |
| User Interface | View | Template |
| Request Handling | Controller | View |

### Django Request-Response Cycle

```
┌─────────────┐
│   Browser   │
│  (Client)   │
└──────┬──────┘
       │ HTTP Request
       │ (GET /mvt-demo/)
       ▼
┌─────────────────┐
│  URL Router     │
│  (urls.py)      │
└──────┬──────────┘
       │ Matches pattern
       │ → calls view function
       ▼
┌─────────────────┐
│     View        │
│  (views.py)     │
└──────┬──────────┘
       │ Queries data
       ▼
┌─────────────────┐
│     Model       │
│  (models.py)    │
│  Database       │
└──────┬──────────┘
       │ Returns data
       ▼
┌─────────────────┐
│     View        │
│  Processes data │
└──────┬──────────┘
       │ Passes to template
       ▼
┌─────────────────┐
│    Template     │
│  (template.html)│
│  Renders HTML   │
└──────┬──────────┘
       │ HTML Response
       ▼
┌─────────────┐
│   Browser   │
│  Displays   │
└─────────────┘
```

### Role of Each Component

#### 1. Model (M)
- Defines data structure
- Represents database tables
- Contains business logic related to data

**Example:**
```python
# models.py
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    
    def __str__(self):
        return self.name
```

#### 2. View (V)
- Handles HTTP requests
- Processes business logic
- Queries models for data
- Renders templates with data

**Example:**
```python
# views.py
from django.shortcuts import render
from .models import Student

def student_list(request):
    students = Student.objects.all()  # Get from Model
    context = {'students': students}  # Prepare data
    return render(request, 'list.html', context)  # Pass to Template
```

#### 3. Template (T)
- HTML structure
- Displays data from views
- Uses Django template language

**Example:**
```html
<!-- list.html -->
<h1>Students</h1>
{% for student in students %}
    <p>{{ student.name }} - {{ student.email }}</p>
{% endfor %}
```

### Complete MVT Flow Example

**File Structure:**
```
project/
├── models.py      (Model)
├── views.py       (View)
└── templates/
    └── list.html  (Template)
```

**Step-by-Step Flow:**

1. **User requests URL**: `http://127.0.0.1:8000/students/`

2. **URL Router** (`urls.py`):
   ```python
   path('students/', views.student_list, name='student_list')
   ```

3. **View** (`views.py`):
   ```python
   def student_list(request):
       students = Student.objects.all()  # Query Model
       return render(request, 'list.html', {'students': students})
   ```

4. **Model** (`models.py`):
   ```python
   class Student(models.Model):
       name = models.CharField(max_length=100)
   ```

5. **Template** (`templates/list.html`):
   ```html
   {% for student in students %}
       {{ student.name }}
   {% endfor %}
   ```

6. **Response**: HTML sent to browser

**Try it:**
- Visit: `http://127.0.0.1:8000/mvt-demo/`
- See live MVT flow demonstration

---

## ☕ Break: 10:30 AM - 10:45 AM

Take a 15-minute break! ☕

---

## 🕥 10:45 AM - Django Setup

### Step-by-Step Installation

#### 1. Prerequisites

- **Python 3.8+** installed
- **pip** (Python package installer)
- **Text Editor** (VS Code, PyCharm, etc.)

**Check Python version:**
```bash
python --version
# Should show: Python 3.8.x or higher
```

#### 2. Create Virtual Environment

**Why?** Isolates project dependencies from system Python.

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

**Expected Output:**
```
(venv) C:\Users\YourName\Projects>
```

The `(venv)` prefix indicates the virtual environment is active.

#### 3. Install Django

```bash
pip install django
```

**Expected Output:**
```
Collecting django
  Downloading Django-5.1.2-py3-none-any.whl (8.1 MB)
Installing collected packages: django
Successfully installed django-5.1.2
```

**Verify Installation:**
```bash
python -m django --version
# Output: 5.1.2
```

#### 4. Create Django Project

```bash
django-admin startproject mysite
cd mysite
```

**Project Structure Created:**
```
mysite/
├── manage.py          # Django management script
└── mysite/            # Project package
    ├── __init__.py
    ├── settings.py    # Project settings
    ├── urls.py        # URL configuration
    ├── asgi.py        # ASGI config
    └── wsgi.py        # WSGI config
```

#### 5. Understanding Project Files

**`manage.py`**
- Django's command-line utility
- Used to run commands: `python manage.py <command>`

**`settings.py`**
- All project settings
- Database configuration
- Installed apps
- Middleware
- Static files settings

**Key Settings:**
```python
# settings.py
INSTALLED_APPS = [
    'django.contrib.admin',      # Admin interface
    'django.contrib.auth',        # Authentication
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

**`urls.py`**
- Root URL configuration
- Maps URLs to views

**`wsgi.py` / `asgi.py`**
- Web server interfaces
- Used for deployment

#### 6. Create Django App

```bash
python manage.py startapp myapp
```

**App Structure:**
```
myapp/
├── __init__.py
├── admin.py          # Admin configuration
├── apps.py           # App configuration
├── models.py         # Database models
├── views.py          # View functions
├── urls.py           # App URL patterns (create this)
└── migrations/       # Database migrations
```

#### 7. Run Development Server

```bash
python manage.py runserver
```

**Expected Output:**
```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
Django version 5.1.2, using settings 'mysite.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

**Access:** Open browser to `http://127.0.0.1:8000/`

You should see Django's default welcome page! 🎉

### Common Commands Reference

```bash
# Create project
django-admin startproject projectname

# Create app
python manage.py startapp appname

# Run server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Django shell
python manage.py shell

# Check for issues
python manage.py check
```

---

## 🕦 11:30 AM - Views & URLs

### Function-Based Views

Views are Python functions that take a web request and return a web response.

**Basic Structure:**
```python
from django.http import HttpResponse

def my_view(request):
    # Process request
    return HttpResponse("Response")
```

### Example 1: Simple View

**Code (`views.py`):**
```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Django!")
```

**URL Configuration (`urls.py`):**
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
]
```

**Try it:**
- Visit: `http://127.0.0.1:8000/views-urls/home/`

### Example 2: Dynamic URL Parameters

**View:**
```python
def greet(request, name):
    return HttpResponse(f"Hello, {name}! Welcome to Django!")
```

**URL Pattern:**
```python
urlpatterns = [
    path('greet/<str:name>/', views.greet, name='greet'),
]
```

**URL Parameter Types:**
- `<str:name>` - String (default)
- `<int:id>` - Integer
- `<slug:slug>` - Slug (letters, numbers, hyphens, underscores)
- `<uuid:uuid>` - UUID
- `<path:path>` - Any string including slashes

**Try it:**
- Visit: `http://127.0.0.1:8000/views-urls/greet/Alice/`
- Try different names: `/greet/John/`, `/greet/Sarah/`

### Example 3: Accessing HttpRequest Object

The `request` object contains information about the HTTP request.

**Common Attributes:**
```python
def request_info(request):
    method = request.method          # GET, POST, etc.
    path = request.path              # /views-urls/request-info/
    get_params = request.GET          # Query parameters
    post_data = request.POST         # Form data
    headers = request.META           # HTTP headers
    
    return HttpResponse(f"Method: {method}, Path: {path}")
```

**Try it:**
- Visit: `http://127.0.0.1:8000/views-urls/request-info/`

### Example 4: Query Parameters (GET)

Access query parameters from URL: `?name=John&age=25`

**View:**
```python
def query_example(request):
    name = request.GET.get('name', 'Guest')  # Default: 'Guest'
    age = request.GET.get('age', 'Unknown')
    
    return HttpResponse(f"Name: {name}, Age: {age}")
```

**URL:**
```python
path('query/', views.query_example, name='query_example'),
```

**Try it:**
- Visit: `http://127.0.0.1:8000/views-urls/query/?name=John&age=25`

### Example 5: JSON Response

Return JSON data (useful for APIs):

```python
from django.http import JsonResponse

def json_response_example(request):
    data = {
        'message': 'This is a JSON response',
        'status': 'success',
        'data': {
            'user': 'John Doe',
            'age': 25
        }
    }
    return JsonResponse(data)
```

**Try it:**
- Visit: `http://127.0.0.1:8000/views-urls/json/`

### URL Routing Patterns

**Basic Pattern:**
```python
path('route/', views.view_function, name='url_name')
```

**With Parameters:**
```python
path('user/<int:user_id>/', views.user_detail, name='user_detail')
```

**Named URLs (Reverse Lookup):**
```python
# In template
{% url 'user_detail' user_id=1 %}
# Generates: /user/1/

# In Python code
from django.urls import reverse
url = reverse('user_detail', args=[1])
```

### Complete Views & URLs Example

**Project Structure:**
```
myapp/
├── views.py
├── urls.py
└── templates/
```

**`views.py`:**
```python
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("Welcome!")

def greet(request, name):
    return HttpResponse(f"Hello, {name}!")

def user_profile(request, user_id):
    return HttpResponse(f"User ID: {user_id}")
```

**`urls.py`:**
```python
from django.urls import path
from . import views

app_name = 'myapp'

urlpatterns = [
    path('', views.home, name='home'),
    path('greet/<str:name>/', views.greet, name='greet'),
    path('user/<int:user_id>/', views.user_profile, name='user_profile'),
]
```

**Main `urls.py` (project level):**
```python
from django.urls import path, include

urlpatterns = [
    path('myapp/', include('myapp.urls')),
]
```

**Try all examples:**
- Visit: `http://127.0.0.1:8000/views-urls/`

---

## 🍱 Lunch: 1:00 PM - 2:00 PM

Enjoy your lunch! 🍱

---

## 🕑 2:00 PM - Models

### Django ORM Introduction

**ORM (Object-Relational Mapping)** allows you to interact with databases using Python code instead of SQL.

**Benefits:**
- Write Python instead of SQL
- Database-agnostic (works with PostgreSQL, MySQL, SQLite, etc.)
- Automatic migrations
- Type safety

### Creating Models

**Basic Model Structure:**
```python
from django.db import models

class ModelName(models.Model):
    field_name = models.FieldType(options)
    
    def __str__(self):
        return self.field_name
```

### Field Types

**Common Field Types:**

| Field Type | Description | Example |
|------------|-------------|---------|
| `CharField` | Short text (max_length required) | `name = models.CharField(max_length=100)` |
| `TextField` | Long text | `description = models.TextField()` |
| `IntegerField` | Whole numbers | `age = models.IntegerField()` |
| `EmailField` | Email with validation | `email = models.EmailField()` |
| `DateField` | Date only | `birth_date = models.DateField()` |
| `DateTimeField` | Date and time | `created_at = models.DateTimeField()` |
| `BooleanField` | True/False | `is_active = models.BooleanField()` |
| `ForeignKey` | Many-to-One relationship | `author = models.ForeignKey(User)` |
| `ManyToManyField` | Many-to-Many relationship | `tags = models.ManyToManyField(Tag)` |

### Student Model Example

**Complete Model (`models_demo/models.py`):**
```python
from django.db import models
from django.utils import timezone

class Student(models.Model):
    # CharField: Short text, max_length required
    name = models.CharField(max_length=100, help_text="Student's full name")
    
    # EmailField: Automatically validates email format
    email = models.EmailField(unique=True, help_text="Student's email address")
    
    # IntegerField: For whole numbers
    age = models.IntegerField(help_text="Student's age")
    
    # DateField: For dates
    # auto_now_add=True: Automatically set when object is created
    enrolled_date = models.DateField(auto_now_add=True)
    
    # BooleanField: True/False values
    is_active = models.BooleanField(default=True)
    
    # TextField: For longer text (optional)
    bio = models.TextField(blank=True, null=True)
    
    # DateTimeField: For date and time
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-enrolled_date']  # Newest first
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
    
    def __str__(self):
        return f"{self.name} ({self.email})"
    
    def get_status(self):
        """Custom method"""
        return "Active" if self.is_active else "Inactive"
```

### Field Options

**Common Options:**

- `max_length` - Maximum length (for CharField)
- `unique=True` - Field must be unique
- `blank=True` - Field can be empty in forms
- `null=True` - Field can be NULL in database
- `default=value` - Default value
- `auto_now=True` - Set to current time on save
- `auto_now_add=True` - Set to current time on creation only

### Registering Model in Admin

**`admin.py`:**
```python
from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'age', 'enrolled_date', 'is_active']
    list_filter = ['is_active', 'enrolled_date']
    search_fields = ['name', 'email']
    readonly_fields = ['created_at', 'updated_at']
```

**Try it:**
- Visit: `http://127.0.0.1:8000/admin/`
- Login with superuser credentials
- See Student model in admin panel

### Migrations

**Migrations** are Django's way of propagating changes to your models into the database schema.

**Step 1: Create Migrations**
```bash
python manage.py makemigrations
```

**Expected Output:**
```
Migrations for 'models_demo':
  models_demo/migrations/0001_initial.py
    - Create model Student
```

**Step 2: Apply Migrations**
```bash
python manage.py migrate
```

**Expected Output:**
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, models_demo, sessions
Running migrations:
  Applying models_demo.0001_initial... OK
```

**What Happens:**
1. Django creates migration files in `migrations/` folder
2. Migration files contain SQL commands
3. `migrate` applies these changes to database
4. Database tables are created/updated

### Creating Superuser

**Command:**
```bash
python manage.py createsuperuser
```

**Prompts:**
```
Username: admin
Email address: admin@example.com
Password: ********
Password (again): ********
Superuser created successfully.
```

**Access Admin:**
- URL: `http://127.0.0.1:8000/admin/`
- Login with superuser credentials
- Add/edit/delete Student records

### Django ORM Queries

**Common Query Operations:**

```python
# Get all objects
students = Student.objects.all()

# Filter objects
active_students = Student.objects.filter(is_active=True)
young_students = Student.objects.filter(age__lt=25)  # age < 25

# Get single object
student = Student.objects.get(id=1)
student = Student.objects.get(email='john@example.com')

# Count
count = Student.objects.count()
active_count = Student.objects.filter(is_active=True).count()

# Create new object
student = Student.objects.create(
    name='John Doe',
    email='john@example.com',
    age=20
)

# Update object
student.age = 21
student.save()

# Delete object
student.delete()
```

**Query Filters:**

- `filter(field=value)` - Exact match
- `filter(field__gt=value)` - Greater than
- `filter(field__lt=value)` - Less than
- `filter(field__contains='text')` - Contains text
- `filter(field__startswith='text')` - Starts with
- `filter(field__endswith='text')` - Ends with

**Try it:**
- Visit: `http://127.0.0.1:8000/models-demo/`
- See students displayed from database

---

## 📝 Exercises & Quiz

### Exercise 1: Create a Blog Post Model

**Task:** Create a `Post` model with:
- `title` (CharField, max 200)
- `content` (TextField)
- `author` (CharField, max 100)
- `published_date` (DateTimeField, auto_now_add)
- `is_published` (BooleanField, default=False)

**Solution:**
```python
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100)
    published_date = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
```

### Exercise 2: Create a View and URL

**Task:** Create a view that displays "Hello, [Your Name]!" and add it to URLs.

**Solution:**
```python
# views.py
def my_name(request, name):
    return HttpResponse(f"Hello, {name}!")

# urls.py
path('hello/<str:name>/', views.my_name, name='my_name'),
```

### Exercise 3: Query Practice

**Task:** Write ORM queries to:
1. Get all active students
2. Get students older than 20
3. Count total students

**Solution:**
```python
# 1. Active students
active = Student.objects.filter(is_active=True)

# 2. Older than 20
older = Student.objects.filter(age__gt=20)

# 3. Count
total = Student.objects.count()
```

### Quiz Questions

1. **What does MVT stand for?**
   - [ ] Model-View-Controller
   - [x] Model-View-Template
   - [ ] Model-View-Transaction

2. **What is the purpose of migrations?**
   - [x] Apply model changes to database
   - [ ] Create new apps
   - [ ] Run the server

3. **Which field type is used for email addresses?**
   - [ ] CharField
   - [x] EmailField
   - [ ] TextField

4. **What does `auto_now_add=True` do?**
   - [x] Sets field to current time when object is created
   - [ ] Updates field every time object is saved
   - [ ] Sets field to a default value

5. **How do you access query parameters in a view?**
   - [x] `request.GET.get('param')`
   - [ ] `request.param`
   - [ ] `request.query.param`

### Try It Yourself Challenges

1. **Challenge 1:** Create a `Product` model with name, price, and description fields. Register it in admin.

2. **Challenge 2:** Create a view that accepts a product ID and displays product details.

3. **Challenge 3:** Add a search feature to filter products by name.

4. **Challenge 4:** Create a view that returns JSON data of all products.

---

## 🚀 Quick Start Guide

### Setup This Project

```bash
# 1. Navigate to project
cd django_fundamentals_workshop

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 3. Install Django
pip install django

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create superuser (optional)
python manage.py createsuperuser

# 6. Run server
python manage.py runserver

# 7. Open browser
# http://127.0.0.1:8000/
```

### Project Structure

```
django_fundamentals_workshop/
├── manage.py
├── README.md
├── django_fundamentals/      # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── intro/                    # Introduction examples
│   ├── views.py
│   └── urls.py
├── mvt_demo/                 # MVT architecture demo
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── views_urls/               # Views & URLs examples
│   ├── views.py
│   └── urls.py
├── models_demo/              # Models examples
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   └── urls.py
└── templates/                # HTML templates
    ├── mvt_demo/
    ├── views_urls/
    └── models_demo/
```

---

## 📚 Additional Resources

- **Official Django Documentation:** https://docs.djangoproject.com/
- **Django Tutorial:** https://docs.djangoproject.com/en/stable/intro/tutorial01/
- **Django for Beginners Book:** https://djangoforbeginners.com/

---

## 🎯 Learning Objectives Achieved

By the end of Day 1, students should understand:

✅ What Django is and why it's used  
✅ MVT architecture and request-response cycle  
✅ How to set up a Django project  
✅ Function-based views and URL routing  
✅ Django models and ORM  
✅ Database migrations  
✅ Admin interface  

---

## 💡 Tips for Students

1. **Practice:** Type code yourself, don't just copy-paste
2. **Experiment:** Modify examples and see what happens
3. **Read Errors:** Error messages are helpful - read them carefully
4. **Use Documentation:** Django docs are excellent - bookmark them
5. **Ask Questions:** Don't hesitate to ask for help

---

## 📞 Support

If you encounter issues:
1. Check error messages carefully
2. Verify Django is installed: `python -m django --version`
3. Ensure virtual environment is activated
4. Check that migrations are applied: `python manage.py migrate`
5. Review the code examples in this README

---

**Happy Learning! 🎓**

*Built for Django Fundamentals Workshop - Day 1*

