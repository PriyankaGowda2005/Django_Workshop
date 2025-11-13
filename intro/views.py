"""
Introduction to Django - Example Views

This module demonstrates basic Django views and how to check Django version.
"""

import django
from django.http import HttpResponse


def django_version(request):
    """
    Example 1: Display Django version
    
    This view demonstrates how to import Django and get its version.
    Shows that Django is properly installed and accessible.
    """
    version = django.get_version()
    return HttpResponse(f"""
    <html>
        <head><title>Django Version</title></head>
        <body style="font-family: Arial; padding: 50px;">
            <h1>🎉 Django is Working!</h1>
            <h2>Django Version: {version}</h2>
            <p>If you can see this, Django is properly installed and running!</p>
            <a href="/">← Back to Home</a>
        </body>
    </html>
    """)


def hello_django(request):
    """
    Example 2: Hello Django!
    
    This is the simplest possible Django view.
    It takes an HttpRequest and returns an HttpResponse.
    """
    return HttpResponse("""
    <html>
        <head><title>Hello Django!</title></head>
        <body style="font-family: Arial; padding: 50px; text-align: center;">
            <h1 style="color: #0C4B33;">Hello, Django! 👋</h1>
            <p style="font-size: 18px;">Welcome to your first Django application!</p>
            <p>This is a simple HttpResponse returned from a view function.</p>
            <a href="/">← Back to Home</a>
        </body>
    </html>
    """)

