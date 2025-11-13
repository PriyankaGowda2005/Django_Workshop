"""
URL Configuration for Introduction App

Demonstrates basic URL routing in Django.
"""

from django.urls import path
from . import views

app_name = 'intro'

urlpatterns = [
    path('version/', views.django_version, name='django_version'),
    path('hello/', views.hello_django, name='hello_django'),
]

