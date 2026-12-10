
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from AppointmentApp.admin import AppointmentInline
from .models import User, Patient, Doctor, Specialty


@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'email')
        }),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    inlines = [AppointmentInline]

    list_display = (
        'last_name',
        'first_name',
        'national_id',
        'phone',
        'birth_date',
    )

    fieldsets = (
        ('Compte', {
            'fields': ('username', 'first_name', 'last_name', 'email')
        }),
        ('Patient', {
            'fields': ('phone', 'birth_date', 'national_id')
        }),
    )


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'last_name',
        'first_name',
        'license_number',
        'phone',
    )

    fieldsets = (
        ('Compte', {
            'fields': ('username', 'first_name', 'last_name', 'email')
        }),
        ('Médecin', {
            'fields': ('phone', 'license_number', 'specialties')
        }),
    )

    ordering = ['license_number']
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    pass
