# 👨‍🏫 Teaching Guide - Django Fundamentals Day 1

This document provides guidance for instructors teaching Django Fundamentals.

## 📅 Session Timeline

### 🕘 9:00 AM - 10:00 AM: Introduction to Django (60 min)

**Topics:**
- What is Django?
- Why use Django?
- Key features
- First Django examples

**Activities:**
1. Show Django version check example
2. Demonstrate "Hello Django" view
3. Explain Django's philosophy

**Live Demo:**
- Visit: `/intro/version/` and `/intro/hello/`
- Show students the code in `intro/views.py`

**Key Points to Emphasize:**
- Django is a web framework, not a language
- "Batteries included" philosophy
- Rapid development capabilities

---

### 🕥 10:00 AM - 10:30 AM: MVT/MVC Architecture (30 min)

**Topics:**
- MVC vs MVT
- Request-response cycle
- Role of each component

**Activities:**
1. Draw MVT diagram on board
2. Show request-response cycle flowchart
3. Live demo of MVT flow

**Live Demo:**
- Visit: `/mvt-demo/`
- Show how data flows: Model → View → Template
- Explain each file's role

**Key Points to Emphasize:**
- MVT is Django's version of MVC
- Clear separation of concerns
- Data flow is unidirectional

**Visual Aid:**
Use the ASCII diagram in README.md or draw on whiteboard

---

### ☕ Break: 10:30 AM - 10:45 AM (15 min)

---

### 🕥 10:45 AM - 11:30 AM: Django Setup (45 min)

**Topics:**
- Virtual environments
- Installing Django
- Project structure
- Running server

**Activities:**
1. Walk through installation step-by-step
2. Explain each file in project structure
3. Run the development server together

**Hands-On:**
- Students create their own project
- Guide them through each command
- Show them the welcome page

**Key Points to Emphasize:**
- Always use virtual environments
- Understand project vs app
- `manage.py` is your friend

**Common Issues:**
- Virtual environment not activated
- Django not installed
- Port 8000 already in use

---

### 🕦 11:30 AM - 1:00 PM: Views & URLs (90 min)

**Topics:**
- Function-based views
- URL routing
- URL parameters
- HttpRequest object

**Activities:**
1. Create simple views together
2. Show URL patterns
3. Demonstrate dynamic parameters
4. Explore HttpRequest properties

**Live Demo:**
- Visit: `/views-urls/`
- Try all examples
- Show code for each

**Hands-On Exercise:**
- Students create their own view
- Add URL pattern
- Test with different parameters

**Key Points to Emphasize:**
- Views are just Python functions
- URL patterns are powerful
- Request object contains everything

---

### 🍱 Lunch: 1:00 PM - 2:00 PM (60 min)

---

### 🕑 2:00 PM - 3:15 PM: Models (75 min)

**Topics:**
- Django ORM
- Creating models
- Field types
- Migrations
- Admin interface

**Activities:**
1. Create Student model together
2. Explain each field type
3. Run migrations
4. Create superuser
5. Add data via admin

**Live Demo:**
- Show model code
- Run migrations
- Access admin panel
- Add/edit/delete students
- Show ORM queries in shell

**Hands-On Exercise:**
- Students create their own model
- Register in admin
- Add sample data

**Key Points to Emphasize:**
- ORM vs raw SQL
- Migrations are important
- Admin is powerful

---

## 🎯 Learning Objectives Checklist

By end of session, students should be able to:

- [ ] Explain what Django is
- [ ] Understand MVT architecture
- [ ] Set up a Django project
- [ ] Create function-based views
- [ ] Configure URL patterns
- [ ] Create models with different field types
- [ ] Run migrations
- [ ] Use Django admin panel
- [ ] Write basic ORM queries

---

## 💡 Teaching Tips

### 1. Start Simple
Begin with the simplest examples and gradually add complexity.

### 2. Show, Don't Just Tell
Always demonstrate code in action. Use the live examples in the project.

### 3. Encourage Questions
Create an open environment. No question is too basic.

### 4. Hands-On Practice
Give students time to code themselves. Don't just lecture.

### 5. Common Mistakes
Address common errors proactively:
- Forgetting to activate virtual environment
- Not running migrations
- URL pattern typos
- Template path issues

### 6. Use Visual Aids
- Draw diagrams on board
- Show file structure
- Use the ASCII diagrams in README

### 7. Real-World Context
Connect concepts to real applications:
- "This is how Instagram stores posts"
- "Facebook uses similar patterns"

---

## 📝 Recommended Exercises

### Exercise 1: Personal Introduction Page
Create a view that displays your name, age, and a short bio.

### Exercise 2: Simple Calculator
Create views for basic math operations (add, subtract, multiply).

### Exercise 3: Book Library
Create a Book model with title, author, and publication date.

### Exercise 4: Dynamic Greeting
Create a view that greets users by name from URL parameter.

---

## 🔧 Troubleshooting Common Issues

### Issue: "No module named 'django'"
**Solution:** Virtual environment not activated or Django not installed

### Issue: "TemplateDoesNotExist"
**Solution:** Check template path in settings.py and file location

### Issue: "No such table"
**Solution:** Run `python manage.py migrate`

### Issue: "Port 8000 already in use"
**Solution:** Use `python manage.py runserver 8001`

### Issue: "CSRF verification failed"
**Solution:** Add `{% csrf_token %}` in forms (will cover in Day 2)

---

## 📚 Additional Resources for Students

- Django Official Docs: https://docs.djangoproject.com/
- Django Tutorial: https://docs.djangoproject.com/en/stable/intro/tutorial01/
- Python.org: https://www.python.org/

---

## ✅ Post-Session Checklist

- [ ] All students have Django installed
- [ ] All students can run the server
- [ ] All students understand MVT
- [ ] All students created at least one view
- [ ] All students created at least one model
- [ ] All students accessed admin panel

---

## 🎓 Assessment Ideas

### Quick Quiz (5 questions)
Use the quiz in README.md

### Practical Assessment
Have students create a simple blog with:
- Post model
- List view
- Detail view
- Admin registration

### Code Review
Review student code together to reinforce concepts

---

**Good luck with your teaching! 🚀**

