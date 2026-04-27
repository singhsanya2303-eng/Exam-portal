from django import forms
from .models import ExamForm

class ExamFormSubmission(forms.ModelForm):
    class Meta:
        model = ExamForm
        fields = ['full_name', 'course', 'year', 'address', 'phone_number']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'}),
            'course': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. B.Tech Computer Science'}),
            'year': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter your address'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 9876543210'}),
        }
        labels = {
            'full_name': 'Full Name',
            'course': 'Course',
            'year': 'Year',
            'address': 'Address',
            'phone_number': 'Phone Number',
        }
