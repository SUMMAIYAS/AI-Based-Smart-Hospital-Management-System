
from django.contrib import admin
from django.utils.html import format_html
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'age',
        'gender',
        'phone',
        'email',
        'photo_preview',
    )

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:50%; object-fit:cover;" />',
                obj.photo.url
            )
        return "No Photo"

    photo_preview.short_description = "Patient Photo"
