# main/forms.py
from django import forms
from .models import Appointment, Service

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['service', 'appointment_date', 'appointment_time', 'comment']  # добавил comment

        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ваш комментарий (необязательно)'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Показываем только активные услуги
        self.fields['service'].queryset = Service.objects.filter(is_active=True)
        self.fields['service'].label = "Услуга"
        self.fields['appointment_date'].label = "Дата"
        self.fields['appointment_time'].label = "Время"
        self.fields['comment'].label = "Комментарий"
