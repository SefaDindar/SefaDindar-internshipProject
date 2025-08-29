"""
URL configuration for HospitalMngmt project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from hospital.views import *
from hospital.views import doctor_directory
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about/', About, name='about'),
    path('contact/', Contact, name='contact'),
    path('services/', Services, name='services'),
    path('',Index, name='home'),
    #admin
    path('login/admin', Login, name='login'),
    # doctor
    path('login/doctor/', Login_Doctor, name='login_doctor'),
    path('doctor_dashboard/', doctor_dashboard, name='doctor_dashboard'),
    # patient
    path('login/patient/', Login_Patient, name='login_patient'),
    path('patient_dashboard/', patient_dashboard, name='patient_dashboard'),

    path('logout/', Logout_admin, name='logout'),
    # doctor
    path('view_doctor/', View_Doctor, name='view_doctor'),
    path('add_doctor/', Add_Doctor, name='add_doctor'),
    path('delete_doctor/<int:pid>/', Delete_Doctor, name='delete_doctor'),
    path("doctor/edit/<int:id>/", edit_doctor, name="edit_doctor"),
    # patient

    path('view_patient/', View_Patient, name='view_patient'),
    path('add_patient/', Add_Patient, name='add_patient'),
    path('delete_patient/<int:pid>/', Delete_Patient, name='delete_patient'),
    path("patient/edit/<int:id>/", edit_patient, name="edit_patient"),
   # appointment
    path('view_appointment/', View_Appointment, name='view_appointment'),
    path('add_appointment/', Add_Appointment, name='add_appointment'),
    path('delete_appointment/<int:pid>/', Delete_Appointment, name='delete_appointment'),
    path("appointment/edit/<int:id>/", edit_appointment, name="edit_appointment"),

    # urls.py
    path('upload_report/', upload_report, name='upload_report'),
    path('view_reports/', view_reports, name='view_reports'),

    # Doctor Directory
    path('doctor_directory/', doctor_directory, name='doctor_directory'),
    

]

if settings.DEBUG:  # sadece development için
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
