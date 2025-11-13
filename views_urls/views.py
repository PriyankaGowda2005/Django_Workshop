"""
Views & URLs - Comprehensive Examples

This module demonstrates:
1. Function-based views
2. URL routing
3. URL parameters
4. HttpRequest object
5. HttpResponse
"""

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


def home(request):
    """
    Example 1: Simple view returning text
    
    This is the most basic Django view.
    Takes an HttpRequest and returns an HttpResponse.
    """
    return HttpResponse("Welcome to Django!")


def greet(request, name):
    """
    Example 2: Dynamic URL parameter
    
    This view accepts a 'name' parameter from the URL.
    URL pattern: greet/<str:name>/
    """
    return HttpResponse(f"Hello, {name}! Welcome to Django!")


def request_info(request):
    """
    Example 3: Accessing HttpRequest object
    
    Demonstrates how to access various properties of the request object:
    - request.method (GET, POST, etc.)
    - request.GET (query parameters)
    - request.POST (form data)
    - request.headers
    - request.path
    """
    info = f"""
    <html>
        <head><title>Request Information</title></head>
        <body style="font-family: monospace; padding: 20px;">
            <h1>HttpRequest Object Information</h1>
            <h2>Basic Information:</h2>
            <ul>
                <li><strong>Method:</strong> {request.method}</li>
                <li><strong>Path:</strong> {request.path}</li>
                <li><strong>Full Path:</strong> {request.get_full_path()}</li>
                <li><strong>Scheme:</strong> {request.scheme}</li>
                <li><strong>Host:</strong> {request.get_host()}</li>
            </ul>
            
            <h2>Headers:</h2>
            <ul>
                <li><strong>User-Agent:</strong> {request.META.get('HTTP_USER_AGENT', 'N/A')}</li>
                <li><strong>Accept:</strong> {request.META.get('HTTP_ACCEPT', 'N/A')}</li>
            </ul>
            
            <h2>Query Parameters (GET):</h2>
            <ul>
                {''.join([f'<li><strong>{key}:</strong> {value}</li>' for key, value in request.GET.items()])}
                {'' if request.GET else '<li>No query parameters</li>'}
            </ul>
            
            <h2>Example Usage:</h2>
            <p>Try adding query parameters: <code>?name=John&age=25</code></p>
            
            <a href="/views-urls/">← Back</a>
        </body>
    </html>
    """
    return HttpResponse(info)


def query_example(request):
    """
    Example 4: Working with GET parameters
    
    Access query parameters from URL: /query/?name=John&age=25
    """
    name = request.GET.get('name', 'Guest')
    age = request.GET.get('age', 'Unknown')
    
    return HttpResponse(f"""
    <html>
        <body style="font-family: Arial; padding: 20px;">
            <h1>Query Parameter Example</h1>
            <p>Name: {name}</p>
            <p>Age: {age}</p>
            <p>Try: <a href="/views-urls/query/?name=Alice&age=22">/query/?name=Alice&age=22</a></p>
            <a href="/views-urls/">← Back</a>
        </body>
    </html>
    """)


def json_response_example(request):
    """
    Example 5: Returning JSON response
    
    Demonstrates JsonResponse for API-like responses.
    """
    data = {
        'message': 'This is a JSON response',
        'status': 'success',
        'data': {
            'user': 'John Doe',
            'age': 25
        }
    }
    return JsonResponse(data)


def views_urls_home(request):
    """
    Home page for Views & URLs examples
    """
    examples = [
        {
            'name': 'Simple View',
            'url': '/views-urls/home/',
            'description': 'Basic HttpResponse example'
        },
        {
            'name': 'Dynamic URL Parameter',
            'url': '/views-urls/greet/Alice/',
            'description': 'URL with parameter: greet/<name>/'
        },
        {
            'name': 'Request Information',
            'url': '/views-urls/request-info/',
            'description': 'Access HttpRequest properties'
        },
        {
            'name': 'Query Parameters',
            'url': '/views-urls/query/?name=John&age=25',
            'description': 'Working with GET parameters'
        },
        {
            'name': 'JSON Response',
            'url': '/views-urls/json/',
            'description': 'Returning JSON data'
        }
    ]
    
    return render(request, 'views_urls/index.html', {'examples': examples})

