"""
Django Admin Configuration for Models Demo

This demonstrates how to register models in Django admin panel.
"""

from django.contrib import admin
from .models import Student, Course


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """
    Admin configuration for Student model.
    
    Customizes how the Student model appears in Django admin.
    """
    # Fields to display in the list view
    list_display = ['name', 'email', 'age', 'enrolled_date', 'is_active', 'get_status']
    
    # Fields that can be used for filtering
    list_filter = ['is_active', 'enrolled_date']
    
    # Fields that can be searched
    search_fields = ['name', 'email']
    
    # Fields that are read-only
    readonly_fields = ['created_at', 'updated_at']
    
    # Fieldsets organize fields in the detail view
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'email', 'age', 'bio')
        }),
        ('Enrollment', {
            'fields': ('enrolled_date', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Collapsible section
        }),
    )


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'instructor']
    search_fields = ['name', 'code', 'instructor']

