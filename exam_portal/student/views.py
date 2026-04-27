from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ExamFormSubmission

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'student/login.html')

@login_required
def dashboard_view(request):
    return render(request, 'student/dashboard.html', {'user': request.user})

@login_required
def exam_form_view(request):
    if request.method == 'POST':
        form = ExamFormSubmission(request.POST)
        if form.is_valid():
            exam_entry = form.save(commit=False)
            exam_entry.user = request.user
            exam_entry.save()
            return redirect('success')
    else:
        form = ExamFormSubmission()
    return render(request, 'student/exam_form.html', {'form': form})

@login_required
def success_view(request):
    return render(request, 'student/success.html')

def logout_view(request):
    logout(request)
    return redirect('login')
