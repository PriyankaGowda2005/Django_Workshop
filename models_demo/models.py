"""
Models Demo - Django ORM Examples

This module demonstrates:
1. Creating Django models
2. Different field types
3. Model methods
4. Model relationships
"""

from django.db import models
from django.utils import timezone


class Student(models.Model):
    """
    Student Model - Demonstrates various Django field types
    
    This model shows:
    - CharField: For short text (name, email)
    - EmailField: For email addresses (with validation)
    - IntegerField: For whole numbers (age)
    - DateField: For dates (enrolled_date)
    - BooleanField: For true/false values (is_active)
    - TextField: For longer text (bio)
    """
    
    # CharField: Short text, max_length is required
    name = models.CharField(max_length=100, help_text="Student's full name")
    
    # EmailField: Automatically validates email format
    email = models.EmailField(unique=True, help_text="Student's email address")
    
    # IntegerField: For whole numbers
    age = models.IntegerField(help_text="Student's age")
    
    # DateField: For dates
    # auto_now_add=True: Automatically set when object is created
    enrolled_date = models.DateField(auto_now_add=True, help_text="Date when student enrolled")
    
    # BooleanField: True/False values
    is_active = models.BooleanField(default=True, help_text="Whether student is currently active")
    
    # TextField: For longer text (optional)
    bio = models.TextField(blank=True, null=True, help_text="Student biography (optional)")
    
    # DateTimeField: For date and time
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        """
        Meta class provides metadata about the model.
        - ordering: Default ordering for queries
        - verbose_name: Human-readable name
        """
        ordering = ['-enrolled_date']  # Newest first
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
    
    def __str__(self):
        """
        String representation of the model.
        This is what you'll see in admin panel and shell.
        """
        return f"{self.name} ({self.email})"
    
    def get_status(self):
        """
        Custom model method.
        Demonstrates adding business logic to models.
        """
        return "Active" if self.is_active else "Inactive"
    
    def days_since_enrollment(self):
        """
        Another custom method example.
        Calculates days since enrollment.
        """
        return (timezone.now().date() - self.enrolled_date).days


class Course(models.Model):
    """
    Course Model - Demonstrates relationships
    
    This shows a ForeignKey relationship with Student.
    """
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    
    # ForeignKey: Many-to-One relationship
    # A course can have many students, but a student can have many courses too
    # (This would typically be ManyToMany, but showing ForeignKey here)
    instructor = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.code} - {self.name}"

