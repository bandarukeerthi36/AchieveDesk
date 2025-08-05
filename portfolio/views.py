from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Student, Project, Certificate, Internship, Faculty
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.urls import reverse
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
import csv
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.contrib.auth.forms import UserCreationForm


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        email = request.POST.get('email', '').strip()
        name = request.POST.get('name', '').strip()
        roll = request.POST.get('roll_number', '').strip()
        branch = request.POST.get('branch')
        year = request.POST.get('year')

        if not all([username, password, confirm_password, email, name, roll, branch, year]):
            messages.error(request, "All fields are required.")
            return render(request, 'portfolio/register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return render(request, 'portfolio/register.html')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'portfolio/register.html')

        user = User.objects.create_user(username=username, password=password, email=email)

        # Prevent duplicate Student creation
        if not Student.objects.filter(user=user).exists():
            Student.objects.create(
                user=user,
                name=name,
                roll_number=roll,
                branch=branch,
                year=year,
                email=email
            )

        messages.success(request, "Registration successful! Please log in.")
        return redirect('login')

    return render(request, 'portfolio/register.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'portfolio/register.html', {'form': form})

# Login view

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            # Redirect based on user role
            if user.is_staff:  # Faculty users are marked as staff
                return redirect('faculty_dashboard')
            else:
                return redirect('dashboard')  # Regular student dashboard
        else:
            return render(request, 'portfolio/login.html', {'error': 'Invalid credentials'})
    return render(request, 'portfolio/login.html')


# Logout
def logout_view(request):
    logout(request)
    return redirect('home')

# Home
def home(request):
    return render(request, 'portfolio/home.html')


@login_required
def dashboard(request):
    student = Student.objects.get(user=request.user)

    projects = Project.objects.filter(student=student)
    certificates = Certificate.objects.filter(student=student)
    internships = Internship.objects.filter(student=student)

    context = {
        'projects_count': projects.count(),
        'verified_projects': projects.filter(is_verified=True).count(),

        'certificates_count': certificates.count(),
        'verified_certificates': certificates.filter(is_verified=True).count(),

        'internships_count': internships.count(),
        'verified_internships': internships.filter(is_verified=True).count(),
    }
    return render(request, 'portfolio/dashboard.html', context)



# Upload Project
@login_required
def upload_project(request):
    if request.method == 'POST':
        student = Student.objects.get(user=request.user)
        Project.objects.create(
            student=student,
            title=request.POST['title'],
            description=request.POST['description'],
            technologies=request.POST['technologies'],
            github_link=request.POST['github_link'],
            file=request.FILES.get('file')
        )
        return redirect('dashboard')
    return render(request, 'portfolio/upload_project.html')

# Upload Certificate
@login_required
def upload_certificate(request):
    if request.method == 'POST':
        student = Student.objects.get(user=request.user)
        Certificate.objects.create(
            student=student,
            title=request.POST['title'],
            issuer=request.POST['issuer'],
            category=request.POST['category'],
            upload=request.FILES['upload']
        )
        return redirect('dashboard')
    return render(request, 'portfolio/upload_certificate.html')

# Upload Internship
@login_required
def upload_internship(request):
    if request.method == 'POST':
        student = Student.objects.get(user=request.user)
        Internship.objects.create(
            student=student,
            company=request.POST['company'],
            role=request.POST['role'],
            start_date=request.POST['start_date'],
            end_date=request.POST['end_date'],
            certificate=request.FILES['certificate']
        )
        return redirect('dashboard')
    return render(request, 'portfolio/upload_internship.html')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Project, Certificate, Internship

@login_required
def my_submissions(request):
    student = Student.objects.get(user=request.user)
    projects = Project.objects.filter(student=student)
    certificates = Certificate.objects.filter(student=student)
    internships = Internship.objects.filter(student=student)

    context = {
        'projects': projects,
        'certificates': certificates,
        'internships': internships,
    }
    return render(request, 'portfolio/my_submissions.html', context)

# Portfolio View
def portfolio_view(request, roll_number):
    student = get_object_or_404(Student, roll_number=roll_number)
    projects = Project.objects.filter(student=student, is_verified=True)
    certificates = Certificate.objects.filter(student=student, is_verified=True)
    internships = Internship.objects.filter(student=student, is_verified=True)

    return render(request, 'portfolio/portfolio_view.html', {
        'student': student,
        'projects': projects,
        'certificates': certificates,
        'internships': internships
    })

def custom_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # ✅ Redirect based on role
            if Faculty.objects.filter(user=user).exists():
                return redirect('faculty_dashboard')
            elif Student.objects.filter(user=user).exists():
                return redirect('dashboard')
            else:
                messages.error(request, "No matching role (Student or Faculty) found.")
                return redirect('custom_login')

        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'portfolio/login.html')

# In portfolio/views.py

def error_page(request):
    return render(request, 'portfolio/error.html')
