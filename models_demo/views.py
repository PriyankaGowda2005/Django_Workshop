"""
Models Demo - Views

Demonstrates how to use models in views.
"""

from django.shortcuts import render
from .models import Student, Course


def models_home(request):
    """
    Home page showing all students
    """
    students = Student.objects.all()
    courses = Course.objects.all()
    
    context = {
        'students': students,
        'courses': courses,
        'total_students': students.count(),
        'active_students': Student.objects.filter(is_active=True).count(),
    }
    
    return render(request, 'models_demo/index.html', context)


def student_detail(request, student_id):
    """
    Show details of a specific student
    """
    student = Student.objects.get(id=student_id)
    return render(request, 'models_demo/student_detail.html', {'student': student})

