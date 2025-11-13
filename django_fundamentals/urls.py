"""
URL configuration for django_fundamentals project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

"""
Main URL Configuration for Django Fundamentals Workshop

This file includes URLs from all teaching apps.
"""

from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    """Home page with links to all examples"""
    return HttpResponse("""
    <html>
        <head>
            <title>Django Fundamentals Workshop - Day 1</title>
            <style>
                body { font-family: Arial, sans-serif; padding: 40px; background: #f5f5f5; }
                .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { color: #0C4B33; }
                .section { margin: 20px 0; padding: 15px; background: #f9f9f9; border-left: 4px solid #0C4B33; }
                a { color: #0C4B33; text-decoration: none; font-weight: bold; }
                a:hover { text-decoration: underline; }
                ul { list-style-type: none; padding-left: 0; }
                li { margin: 10px 0; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🎓 Django Fundamentals Workshop - Day 1</h1>
                <p>Welcome! Click on any section below to explore Django concepts.</p>
                
                <div class="section">
                    <h2>🕘 9:00 AM - Introduction to Django</h2>
                    <ul>
                        <li>📌 <a href="/intro/version/">Check Django Version</a></li>
                        <li>👋 <a href="/intro/hello/">Hello Django!</a></li>
                    </ul>
                </div>
                
                <div class="section">
                    <h2>🕥 10:00 AM - MVT Architecture</h2>
                    <ul>
                        <li>🏗️ <a href="/mvt-demo/">MVT Explanation & Flow</a></li>
                        <li>📝 <a href="/mvt-demo/simple/">Simple MVT Example</a></li>
                    </ul>
                </div>
                
                <div class="section">
                    <h2>🕦 11:30 AM - Views & URLs</h2>
                    <ul>
                        <li>🔗 <a href="/views-urls/">All Views & URLs Examples</a></li>
                    </ul>
                </div>
                
                <div class="section">
                    <h2>🕑 2:00 PM - Models</h2>
                    <ul>
                        <li>📊 <a href="/models-demo/">Models Demo</a></li>
                        <li>⚙️ <a href="/admin/">Django Admin Panel</a></li>
                    </ul>
                </div>
                
                <div class="section">
                    <h2>📚 Documentation</h2>
                    <p>See README.md for complete explanations and code examples.</p>
                </div>
            </div>
        </body>
    </html>
    """)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="workshop_home"),
    path("intro/", include("intro.urls")),
    path("mvt-demo/", include("mvt_demo.urls")),
    path("views-urls/", include("views_urls.urls")),
    path("models-demo/", include("models_demo.urls")),
]
