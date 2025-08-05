from django.urls import path
from . import views
from . import faculty_views

urlpatterns = [
    # Student & Public Views
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='custom_login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload_project/', views.upload_project, name='upload_project'),
    path('upload_certificate/', views.upload_certificate, name='upload_certificate'),
    path('upload_internship/', views.upload_internship, name='upload_internship'),
    path('portfolio/<str:roll_number>/', views.portfolio_view, name='portfolio_view'),
    path('my_submissions/', views.my_submissions, name='my_submissions'),

    # Faculty Views
    path('faculty/dashboard/', faculty_views.faculty_dashboard, name='faculty_dashboard'),
    path('faculty/verify/', faculty_views.verify_submissions, name='verify_submissions'),

    # Approve/Reject Submissions
    path('faculty/verify/project/<int:project_id>/', faculty_views.verify_project, name='verify_project'),
    path('faculty/reject/project/<int:project_id>/', faculty_views.reject_project, name='reject_project'),

    path('faculty/verify/certificate/<int:certificate_id>/', faculty_views.verify_certificate, name='verify_certificate'),
    path('faculty/reject/certificate/<int:certificate_id>/', faculty_views.reject_certificate, name='reject_certificate'),

    path('faculty/verify/internship/<int:internship_id>/', faculty_views.verify_internship, name='verify_internship'),
    path('faculty/reject/internship/<int:internship_id>/', faculty_views.reject_internship, name='reject_internship'),

    # Exports
    path('faculty/export/csv/', faculty_views.export_csv, name='export_csv'),
    path('faculty/export/pdf/', faculty_views.export_pdf, name='export_pdf'),
]
