
from django.shortcuts import render

from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from medical_records.models import MedicalRecord
from emergency.models import EmergencyRequest


def home(request):

    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.count()
    total_appointments = Appointment.objects.count()
    total_records = MedicalRecord.objects.count()

    total_emergencies = EmergencyRequest.objects.count()

    pending_appointments = Appointment.objects.filter(
        status='Pending'
    ).count()

    confirmed_appointments = Appointment.objects.filter(
        status='Confirmed'
    ).count()

    pending_emergencies = EmergencyRequest.objects.filter(
        status='Pending'
    ).count()

    context = {
        "total_patients": total_patients,
        "total_doctors": total_doctors,
        "total_appointments": total_appointments,
        "total_records": total_records,
        "total_emergencies": total_emergencies,
        "pending_appointments": pending_appointments,
        "confirmed_appointments": confirmed_appointments,
        "pending_emergencies": pending_emergencies,
    }

    return render(request, "home.html", context)
