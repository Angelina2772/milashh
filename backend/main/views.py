from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Service, Appointment, ServiceCategory
from .forms import AppointmentForm








# Главная страница
def index(request):
    all_services = Service.objects.filter(is_active=True)
    return render(request, 'index.html', {'all_services': all_services})

def services_page(request, slug):
    category = get_object_or_404(ServiceCategory, slug=slug)
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'services_page.html', {
        'category': category,
        'services': services,
        'appointment_form': appointment_form,
        'user': request.user,  # <-- добавляем пользователя
    })




# Регистрация пользователя
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('profile')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        user=request.user
    )

    if appointment.status != 'cancelled':
        appointment.status = 'cancelled'
        appointment.save()

    return redirect('profile')

# Профиль пользователя
@login_required
def profile(request):
    appointments = Appointment.objects.filter(user=request.user)
    all_services = Service.objects.filter(is_active=True)  # вот этот список нужен для формы
    return render(request, 'accounts/profile.html', {
        'appointments': appointments,
        'all_services': all_services
    })


def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id, user=request.user)
    appointment.status = 'cancelled'
    appointment.save()
    return redirect('profile')

# Контакты

def konta(request):
    all_services = Service.objects.filter(is_active=True)
    return render(request, 'konta.html', {'all_services': all_services})

# О нас
def mi(request):
    slides = [1, 2, 3, 4, 5]
    all_services = Service.objects.filter(is_active=True)  # добавляем услуги
    return render(request, 'mi.html', {'slides': slides, 'all_services': all_services})


# Создание записи через форму
@login_required
def make_appointment(request):
    if request.method == 'POST':
        service_id = request.POST.get('service')
        date = request.POST.get('appointment_date')
        time = request.POST.get('appointment_time')
        service = get_object_or_404(Service, id=service_id)
        Appointment.objects.create(
            user=request.user,
            service=service,
            appointment_date=date,
            appointment_time=time,
            status='new'
        )
        return redirect('profile')
    return redirect('index')

# Страницы услуг (для всех пользователей, дизайн всегда отображается)
def maik(request):
    category = get_object_or_404(ServiceCategory, slug='makeup')
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'maik.html', {
        'services': services,
        'appointment_form': appointment_form
    })

def parik(request):
    category = get_object_or_404(ServiceCategory, slug='parik')
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'parik.html', {
        'services': services,
        'appointment_form': appointment_form
    })

def nogt(request):
    category = get_object_or_404(ServiceCategory, slug='nogt')
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'nogt.html', {
        'services': services,
        'appointment_form': appointment_form
    })

def resn(request):
    category = get_object_or_404(ServiceCategory, slug='resn')
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'resn.html', {
        'services': services,
        'appointment_form': appointment_form
    })

def kosmet(request):
    category = get_object_or_404(ServiceCategory, slug='kosmet')
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'kosmet.html', {
        'services': services,
        'appointment_form': appointment_form
    })

def spa(request):
    category = get_object_or_404(ServiceCategory, slug='spa')
    services = Service.objects.filter(category=category, is_active=True)
    appointment_form = AppointmentForm()
    return render(request, 'spa.html', {
        'services': services,
        'appointment_form': appointment_form
    })
