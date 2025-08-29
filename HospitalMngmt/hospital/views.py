from multiprocessing import context
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from.models import *
from django.contrib.auth import authenticate, login, logout  
from .models import MedicalReport, Patient

# Create your views here.
def About(request):
    context = {
        "doctors_count": Doctor.objects.count(),
        "patients_count": Patient.objects.count(),
        "appointments_count": Appointment.objects.count(),
    }
    return render(request, 'about.html', context)

def Contact(request):
    return render(request, 'contact.html')

def Services(request):
    return render(request, 'services.html')

def Index(request):
    if not request.user.is_staff:
        return redirect('login')
    doctors = Doctor.objects.all()
    patients = Patient.objects.all()
    appointments = Appointment.objects.all()

    d = 0;
    p = 0;
    a = 0;
    for i in doctors:
        d += 1
    for i in patients:
        p += 1
    for i in appointments:
        a += 1
    d1 = {'d': d, 'p': p, 'a': a}

    return render(request, 'index.html',d1)

# ---- ADMIN LOGIN ----- 
def Login(request):
    error=""
    if request.method == "POST":
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(username=u, password=p)

        try:
            if user.is_staff:
                login(request, user)
                error = "no"
            else:
                error = "yes"

        except:
            error = "yes"
    d = {'error': error}
    return render(request, 'login.html', d)


# --- DOCTOR LOGIN ---
def Login_Doctor(request):
    error = ""
    if request.method == "POST":
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(username=u, password=p)
        try:
            if user and hasattr(user, 'doctorprofile'):
                login(request, user)
                error = "no"
            else:
                error = "yes"
        except:
            error = "yes"
    return render(request, 'doctor_login.html', {'error': error})

def doctor_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login_doctor')
    
    return render(request, 'doctor_dashboard.html')

# --- PATİENT LOGİN ----
def Login_Patient(request):
    error = ""
    if request.method == "POST":
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(username=u, password=p)
        try:
            if user and hasattr(user, 'patientprofile'):
                login(request, user)
                error = "no"
            else:
                error = "yes"
        except:
            error = "yes"
    return render(request, 'patient_login.html', {'error': error})
    

def patient_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login_patient')
    return render(request, 'patient_dashboard.html')

def Logout_admin(request): ##
    if not request.user.is_staff:
        return redirect('login')
    logout(request)
    return redirect('login')



def View_Doctor(request):
    if not request.user.is_staff:
        return redirect('login')
    
    from.models import Doctor
    doctor = Doctor.objects.all()
    d = {'doctor': doctor}
    return render(request, 'view_doctor.html', d)

def Add_Doctor(request):
    error=""
    if not request.user.is_staff:
        return redirect('login')
    if request.method == "POST":
        tc = request.POST['tc']
        first_name= request.POST['firstName']
        last_name = request.POST['lastName']
        specialty = request.POST['specialty']
        rank=request.POST['rank']
        phone = request.POST['phone']
        email = request.POST['email']

        try:
            Doctor.objects.create(tc=tc, firstName=first_name, lastName=last_name, specialty=specialty, rank=rank, phone=phone, email=email)
            error = "no"
        except:
            error = "yes"

    d = {'error': error}
    return render(request, 'add_doctor.html', d)

def Delete_Doctor(request, pid):
    if not request.user.is_staff:
        return redirect('login')
    
    doctor = Doctor.objects.get(id=pid)
    doctor.delete()
    return redirect('view_doctor')
   
from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor
from .forms import AppointmentForm, DoctorForm, PatientForm   # Form kullanacağız

def edit_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    if request.method == "POST":
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect("view_doctor")  # doktor listesine yönlendir
    else:
        form = DoctorForm(instance=doctor)
    return render(request, "edit_doctor.html", {"form": form})


def Add_Patient(request):
    error=""
    if not request.user.is_staff:
        return redirect('login')
    if request.method == "POST":
        tc = request.POST['tc']
        first_name= request.POST['firstName']
        last_name = request.POST['lastName']
        birth_date = request.POST['birthDate']
        gender = request.POST['gender']
        phone = request.POST['phone']
        email = request.POST['email']
        address = request.POST['address']

        try:
            Patient.objects.create(tc=tc, firstName=first_name, lastName=last_name, birthDate=birth_date, gender=gender, phone=phone, email=email, address=address)
            error = "no"
        except:
            error = "yes"

    d = {'error': error}
    return render(request, 'add_patient.html', d)

def View_Patient(request):
    if not request.user.is_staff:
        return redirect('login')

    from.models import Patient
    patient = Patient.objects.all()
    d = {'patient': patient}
    return render(request, 'view_patient.html', d)

def Delete_Patient(request, pid):
    if not request.user.is_staff:
        return redirect('login')

    patient = Patient.objects.get(id=pid)
    patient.delete()
    return redirect('view_patient')

def edit_patient(request, id):
    patient = get_object_or_404(Patient, id=id)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("view_patient")  # hasta listesine yönlendir
    else:
        form = PatientForm(instance=patient)
    return render(request, "edit_patient.html", {"form": form})



def View_Appointment(request):
    if not request.user.is_staff:
        return redirect('login')
    appointments = Appointment.objects.all()
    
    for appt in appointments:
        appt.update_status()

    return render(request, "view_appointment.html", {"appointments": appointments})

def Add_Appointment(request):
    error=""
    if not request.user.is_staff:
        return redirect('login')
    doctor = Doctor.objects.all()
    patient = Patient.objects.all()
    if request.method == "POST":
        d= request.POST['doctor']
        p = request.POST['patient']
        d1 = request.POST['date']
        t = request.POST['time']

        doctor1 = Doctor.objects.filter(id=d).first()
        patient1 = Patient.objects.filter(id=p).first()
        
        if Appointment.objects.filter(doctor=doctor1, date=d1, time=t).exists():
            error = "yes"
        else:
            try:
                Appointment.objects.create(doctor=doctor1, patient=patient1, date=d1, time=t)
                error = "no"
            except:
                error = "yes"

    d = {'doctor':doctor,'patient':patient,'error': error}
    return render(request, 'add_appointment.html', d)

def edit_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":
        appointment.patient_id = request.POST.get("patient")
        appointment.doctor_id = request.POST.get("doctor")
        appointment.date = request.POST.get("date")
        appointment.time = request.POST.get("time")
        appointment.description = request.POST.get("description")
        appointment.save()
        return redirect("view_appointment")

    return render(request, "edit_appointment.html", {
        "form": appointment,
        "patients": patients,
        "doctors": doctors
    })


def Delete_Appointment(request, pid):
    if not request.user.is_staff:
        return redirect('login')

    appointment = Appointment.objects.get(id=pid)
    appointment.delete()
    return redirect('view_appointment')







def upload_report(request):
    if request.method == "POST":
        patient_id = request.POST['patient']
        file = request.FILES['file']   # çok önemli! dosya request.FILES içinde gelir
        description = request.POST.get('description', '')

        patient = Patient.objects.get(id=patient_id)

        MedicalReport.objects.create(
            patient=patient,
            file=file,
            description=description
        )
        return redirect('view_reports')  # yükleme sonrası liste sayfasına yönlendir

    patients = Patient.objects.all()
    return render(request, 'upload_report.html', {'patients': patients})

# views.py
def view_reports(request):
    reports = MedicalReport.objects.all()
    return render(request, 'view_reports.html', {'reports': reports})


def doctor_directory(request):
    doctors = Doctor.objects.filter(rank__in=["md", "spec", "asst_prof", "assoc_prof", "prof"])
    return render(request, 'doctor_directory.html', {'doctors': doctors})