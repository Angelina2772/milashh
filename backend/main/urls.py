from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('services/<slug:slug>/', views.services_page, name='services_page'),
path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile, name='profile'),
path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('make_appointment/', views.make_appointment, name='make_appointment'),
    path('mi/', views.mi, name='mi'),
    path('konta/', views.konta, name='konta'),
      path(
        'appointment/cancel/<int:appointment_id>/',
        views.cancel_appointment,
        name='cancel_appointment'
    ),
]


