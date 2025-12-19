from django import forms
from .models import Appointment, Service

class AppointmentForm(forms.ModelForm):
    service = forms.ModelChoiceField(queryset=Service.objects.filter(), empty_label="Выберите услугу")

    class Meta:
        model = Appointment
        fields = ['service', 'appointment_date', 'appointment_time']  # правильные имена полей
