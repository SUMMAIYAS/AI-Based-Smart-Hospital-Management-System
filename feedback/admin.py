
from django.contrib import admin
from .models import PatientFeedback, DoctorFeedback


@admin.register(PatientFeedback)
class PatientFeedbackAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('patient__name', 'doctor__name', 'comment')


@admin.register(DoctorFeedback)
class DoctorFeedbackAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('doctor__name', 'patient__name', 'note')
