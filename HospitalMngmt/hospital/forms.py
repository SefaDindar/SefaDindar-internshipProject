from django import forms
from .models import Appointment, Doctor, Patient

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = "__all__"  # tüm alanlar editlenebilir

   
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = "__all__"


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = "__all__"