"""
URL Configuration for Models Demo
"""

from django.urls import path
from . import views

app_name = 'models_demo'

urlpatterns = [
    path('', views.models_home, name='home'),
    path('student/<int:student_id>/', views.student_detail, name='student_detail'),
]

