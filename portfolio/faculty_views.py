from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.utils.encoding import smart_str
import csv
from io import BytesIO

from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

from .models import Project, Certificate, Internship, Student, Faculty

@login_required
def faculty_dashboard(request):
    faculty_user = request.user
    faculty = get_object_or_404(Faculty, user=faculty_user)
    department = faculty.department

    students = Student.objects.filter(branch=department)
    projects = Project.objects.filter(student__in=students)
    certificates = Certificate.objects.filter(student__in=students)
    internships = Internship.objects.filter(student__in=students)

    context = {
        'department': department,
        'students_count': students.count(),
        'verified_projects_count': projects.filter(is_verified=True).count(),
        'pending_projects_count': projects.filter(is_verified=False).count(),
        'verified_certificates_count': certificates.filter(is_verified=True).count(),
        'pending_certificates_count': certificates.filter(is_verified=False).count(),
        'verified_internships_count': internships.filter(is_verified=True).count(),
        'pending_internships_count': internships.filter(is_verified=False).count(),
        'unverified_projects_list': projects.filter(is_verified=False),
        'unverified_certificates_list': certificates.filter(is_verified=False),
        'unverified_internships_list': internships.filter(is_verified=False),
    }
    return render(request, 'portfolio/faculty_dashboard.html', context)

@login_required
def verify_submissions(request):
    faculty = get_object_or_404(Faculty, user=request.user)
    department = faculty.department

    projects = Project.objects.filter(student__branch=department, is_verified=False)
    certificates = Certificate.objects.filter(student__branch=department, is_verified=False)
    internships = Internship.objects.filter(student__branch=department, is_verified=False)

    context = {
        'projects': projects,
        'certificates': certificates,
        'internships': internships,
    }
    return render(request, 'portfolio/faculty_verify_submissions.html', context)

@login_required
def verify_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project.is_verified = True
    project.save()
    return redirect('verify_submissions')

@login_required
def reject_project(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    project.is_verified = False
    project.save()
    return redirect('verify_submissions')

@login_required
def verify_certificate(request, certificate_id):
    certificate = get_object_or_404(Certificate, id=certificate_id)
    certificate.is_verified = True
    certificate.save()
    return redirect('verify_submissions')

@login_required
def reject_certificate(request, certificate_id):
    certificate = get_object_or_404(Certificate, id=certificate_id)
    certificate.is_verified = False
    certificate.save()
    return redirect('verify_submissions')

@login_required
def verify_internship(request, internship_id):
    internship = get_object_or_404(Internship, id=internship_id)
    internship.is_verified = True
    internship.save()
    return redirect('verify_submissions')

@login_required
def reject_internship(request, internship_id):
    internship = get_object_or_404(Internship, id=internship_id)
    internship.is_verified = False
    internship.save()
    return redirect('verify_submissions')

@login_required
def export_csv(request):
    faculty = get_object_or_404(Faculty, user=request.user)
    department = faculty.department

    students = Student.objects.filter(branch=department)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=student_data.csv'

    writer = csv.writer(response)
    writer.writerow(['Name', 'Roll Number', 'Email', 'Department', 'GitHub Link'])

    for student in students:
        writer.writerow([
            student.name,
            student.roll_number,
            student.user.email,
            student.branch,
            student.github_link or ''
        ])

    return response

@login_required
def export_pdf(request):
    faculty = get_object_or_404(Faculty, user=request.user)
    department = faculty.department

    students = Student.objects.filter(branch=department)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename=student_data.pdf'

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(f"Student Data - {department}", styles['Title']))
    elements.append(Spacer(1, 12))

    data = [['Name', 'Roll Number', 'Email', 'Department', 'GitHub Link']]
    for student in students:
        data.append([
            student.name,
            student.roll_number,
            student.user.email,
            student.branch,
            student.github_link or ''
        ])

    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.orange),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ]))

    elements.append(table)
    doc.build(elements)
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')
