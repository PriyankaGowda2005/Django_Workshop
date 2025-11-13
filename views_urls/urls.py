"""
URL Configuration for Views & URLs Demo

Demonstrates various URL patterns and routing techniques.
"""

from django.urls import path
from . import views

app_name = 'views_urls'

urlpatterns = [
    # Home page for views_urls examples
    path('', views.views_urls_home, name='home'),
    
    # Example 1: Simple view
    path('home/', views.home, name='simple_home'),
    
    # Example 2: Dynamic URL parameter
    # <str:name> captures a string parameter named 'name'
    path('greet/<str:name>/', views.greet, name='greet'),
    
    # Example 3: Request information
    path('request-info/', views.request_info, name='request_info'),
    
    # Example 4: Query parameters
    path('query/', views.query_example, name='query_example'),
    
    # Example 5: JSON response
    path('json/', views.json_response_example, name='json_response'),
]

