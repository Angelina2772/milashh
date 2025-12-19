from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from .models import Appointment
from .forms import AppointmentForm
from .models import Service


def index(request):
    services = Service.objects.all()
    return render(request, 'index.html', {'services': services})

# Регистрация
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # автоматически логиним пользователя после регистрации
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('profile')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

# Вход
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Неправильное имя пользователя или пароль')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

# Выход
def logout_view(request):
    logout(request)
    return redirect('login')

# Профиль
@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')


@login_required(login_url='login')
def make_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()
            return redirect('profile')  # После записи идем в профиль
    else:
        form = AppointmentForm()
    
    services = Service.objects.all()
    return render(request, 'accounts/make_appointment.html', {'form': form, 'services': services})
