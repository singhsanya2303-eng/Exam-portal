from django.contrib import admin
from .models import ExamForm

@admin.register(ExamForm)
class ExamFormAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'course', 'year', 'phone_number', 'submitted_at']
    list_filter = ['year', 'course']
    search_fields = ['full_name', 'course', 'phone_number']
