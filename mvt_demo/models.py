"""
MVT Architecture Demo - Model Example

This demonstrates the Model part of MVT architecture.
"""

from django.db import models


class Student(models.Model):
    """
    Simple Student model to demonstrate Django Models.
    
    This represents the 'M' (Model) in MVT architecture.
    Models define the data structure and database schema.
    """
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.name} - {self.course}"

