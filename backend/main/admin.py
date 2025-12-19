from django.contrib import admin
from .models import Service, ServiceCategory, Appointment


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'price', 'duration', 'is_active')
    list_editable = ('price', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('title',)


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('is_active',)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'service', 'appointment_date', 'appointment_time', 'status')
    list_filter = ('status', 'appointment_date')
