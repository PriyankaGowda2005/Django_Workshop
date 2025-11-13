"""
URL Configuration for MVT Demo App
"""

from django.urls import path
from . import views

app_name = 'mvt_demo'

urlpatterns = [
    path('', views.mvt_explanation, name='mvt_explanation'),
    path('simple/', views.simple_mvt, name='simple_mvt'),
]

