from django import forms
from django.contrib.auth.models import User
from .models import Student
from .models import Project
from .models import Certificate
from .models import Internship

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['roll_no', 'branch', 'year', 'photo', 'resume']

class ProjectUploadForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'tech_stack', 'github_link', 'file']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    class ProjectUploadForm(forms.ModelForm):
        class Meta:
            model = Project
            fields = ['title', 'description', 'tech_stack', 'github_link', 'file']
            widgets = {
                'description': forms.Textarea(attrs={'rows': 4}),
            }

class CertificateUploadForm(forms.ModelForm):
    class Meta:
        model = Certificate
        fields = ['title', 'issuer', 'category', 'file']


class InternshipUploadForm(forms.ModelForm):
    class Meta:
        model = Internship
        fields = ['title', 'company', 'duration', 'role', 'file']
