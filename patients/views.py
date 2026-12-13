
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Patient
from appointments.models import Appointment


@login_required
def patient_dashboard(request):

    patient = Patient.objects.filter(user=request.user).first()

    if patient:
        appointments = Appointment.objects.filter(patient=patient)
    else:
        appointments = Appointment.objects.none()

    total_appointments = appointments.count()

    pending_appointments = appointments.filter(
        status='Pending'
    ).count()

    confirmed_appointments = appointments.filter(
        status='Confirmed'
    ).count()

    cancelled_appointments = appointments.filter(
        status='Cancelled'
    ).count()

    recent_appointments = appointments.order_by(
        '-appointment_date'
    )[:5]

    return render(request, 'patient_dashboard.html', {
        'patient': patient,
        'patient_photo': patient.photo if patient and patient.photo else None,
        'total_appointments': total_appointments,
        'pending_appointments': pending_appointments,
        'confirmed_appointments': confirmed_appointments,
        'cancelled_appointments': cancelled_appointments,
        'recent_appointments': recent_appointments,
    })


@login_required
def patient_profile(request):

    patient = Patient.objects.filter(user=request.user).first()

    if not patient:
        return redirect('patient_dashboard')

    if request.method == 'POST':

        patient.name = request.POST.get('name')
        patient.age = request.POST.get('age')
        patient.gender = request.POST.get('gender')
        patient.phone = request.POST.get('phone')
        patient.email = request.POST.get('email')
        patient.address = request.POST.get('address')

        if request.FILES.get('photo'):
            patient.photo = request.FILES.get('photo')

        patient.save()

    return render(request, 'patient_profile.html', {
        'patient': patient
    })


@login_required
def view_patient_profile(request):

    patient = Patient.objects.filter(user=request.user).first()

    return render(request, 'view_patient_profile.html', {
        'patient': patient
    })
