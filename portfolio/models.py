from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone  # ✅ Required for timezone.now

YEAR_CHOICES = [(str(i), str(i)) for i in range(1, 5)]
BRANCH_CHOICES = [
    ('CSE', 'Computer Science'),
    ('ECE', 'Electronics'),
    ('ME', 'Mechanical'),
    ('CE', 'Civil'),
    ('EEE', 'Electrical'),
]

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    branch = models.CharField(max_length=50, choices=BRANCH_CHOICES)
    year = models.CharField(max_length=10, choices=YEAR_CHOICES)
    email = models.EmailField(default="224g1a0559@srit.ac.in")  # ✅ Added default
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.roll_number})"

class Project(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    technologies = models.CharField(max_length=200)
    github_link = models.URLField(blank=True)
    file = models.FileField(upload_to='projects/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Certificate(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    issuer = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    upload = models.FileField(upload_to='certificates/')
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Internship(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    start_date = models.DateField(default=timezone.now)  # ✅ Added default
    end_date = models.DateField(default=timezone.now)    # ✅ Added default
    certificate = models.FileField(upload_to='internships/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.role} @ {self.company}"

from django.contrib.auth.models import User
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Faculty(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    email = models.EmailField()  # ✅ optional addition

    def __str__(self):
        return f"{self.name} ({self.department})"
