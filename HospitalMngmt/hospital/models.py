from django.db import models
from django.utils import timezone
import datetime
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User


# Create your models here.

class Doctor(models.Model):
    RANK_CHOICES = [
    ("md", "Medical Doctor (MD)"),
    ("spec", "Specialist (Spec.)"),
    ("asst_prof", "Assistant Professor (Asst. Prof.)"),
    ("assoc_prof", "Associate Professor (Assoc. Prof.)"),
    ("prof", "Professor (Prof.)"),
]
    
    tc = models.CharField(max_length=11, unique=True)
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50)  
    specialty = models.CharField(max_length=50, blank=False, null=False)
    rank = models.CharField(max_length=20, choices=RANK_CHOICES)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(max_length=100)

    def __str__(self):
        return f"{self.firstName} {self.lastName} ({self.get_rank_display()})"

class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialty = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.user.username

class Patient(models.Model):
    tc = models.CharField(max_length=11, unique=True)
    firstName = models.CharField(max_length=50)
    lastName = models.CharField(max_length=50) 
    birthDate = models.DateField(blank=False, null=False)
    gender = models.CharField(max_length=10)
    phone =  models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(max_length=100)
    address = models.CharField(max_length=200)
    
    def clean(self):
        if not self.tc.isdigit() or len(self.tc) != 11:
            raise ValidationError("Turkish ID must be 11 digits.Try again.")

    def __str__(self):
        return self.firstName

class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.user.username

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
   
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("active", "Active"),
        ("completed", "Completed"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    def update_status(self):
        now = timezone.localtime()  # sistem saati
        appointment_datetime = timezone.make_aware(
            datetime.datetime.combine(self.date, self.time)
        )

        # her hastanın randevu süresi 15 dakikadır.
        duration = datetime.timedelta(minutes=15)
        end_time = appointment_datetime + duration
        # gelecekteyse
        if appointment_datetime > now:
            self.status = "pending"
        # aynı gün + saat eşleşiyorsa aktif
        elif appointment_datetime <= now < end_time:
            self.status = "active"
        # geçmişteyse
        else:
            self.status = "completed"
        self.save()


    def __str__(self):
        return self.doctor.firstName + " - " + self.patient.firstName
    

# models.py


class MedicalReport(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    file = models.FileField(upload_to='reports/')  # media/reports/ içine kaydedilir
    description = models.CharField(max_length=255, blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.firstName} - {self.file.name}"

