"""
MVT Architecture Demo - View Example

This demonstrates the View part of MVT architecture.
Views handle the business logic and return responses.
"""

from django.shortcuts import render
from .models import Student


def mvt_explanation(request):
    """
    Demonstrates MVT Architecture Flow
    
    This view:
    1. Gets data from Model (M)
    2. Processes it in View (V)
    3. Passes it to Template (T)
    """
    # Get data from Model (M)
    students = Student.objects.all()
    
    # Process data in View (V)
    context = {
        'students': students,
        'total_students': students.count(),
        'mvt_explanation': {
            'model': 'Defines data structure and database schema',
            'view': 'Handles business logic and HTTP requests',
            'template': 'Renders HTML with dynamic data'
        }
    }
    
    # Pass to Template (T) - template renders the response
    return render(request, 'mvt_demo/mvt_flow.html', context)


def simple_mvt(request):
    """
    Simple MVT example showing the flow
    """
    data = {
        'message': 'Hello from View!',
        'data_from_model': 'This would come from a Model in real applications'
    }
    return render(request, 'mvt_demo/simple_example.html', data)

