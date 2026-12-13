
from django.contrib import admin
from .models import EmergencyRequest, Ambulance


@admin.register(EmergencyRequest)
class EmergencyRequestAdmin(admin.ModelAdmin):

    list_display = (
        'patient',
        'emergency_type',
        'ambulance',
        'location',
        'request_date',
        'status'
    )

    list_filter = ('status', 'emergency_type')

    search_fields = ('patient__name', 'location')

    list_editable = ('status', 'ambulance')

    def update_ambulance_availability(self, ambulance):

        if not ambulance:
            return

        active_requests = EmergencyRequest.objects.filter(
            ambulance=ambulance,
            status__in=['Approved', 'Dispatched']
        ).exists()

        if active_requests:
            ambulance.availability = 'On Duty'
        else:
            ambulance.availability = 'Available'

        ambulance.save()

    def save_model(self, request, obj, form, change):

        old_ambulance = None

        if change:
            old_obj = EmergencyRequest.objects.get(pk=obj.pk)
            old_ambulance = old_obj.ambulance

        super().save_model(request, obj, form, change)

        # Update the previously assigned ambulance if changed
        if old_ambulance and old_ambulance != obj.ambulance:
            self.update_ambulance_availability(old_ambulance)

        # Update the currently assigned ambulance
        if obj.ambulance:
            self.update_ambulance_availability(obj.ambulance)


@admin.register(Ambulance)
class AmbulanceAdmin(admin.ModelAdmin):

    list_display = (
        'ambulance_number',
        'driver_name',
        'driver_phone',
        'availability'
    )

    list_filter = ('availability',)

    search_fields = ('ambulance_number', 'driver_name')

    list_editable = ('availability',)
