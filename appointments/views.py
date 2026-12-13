
from django.db import models
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST

from .models import Appointment
from patients.models import Patient
from doctors.models import Doctor


def staff_check(user):
    return user.is_staff or user.is_superuser


@login_required
def book_appointment(request):

    patient = Patient.objects.filter(user=request.user).first()
    patients = Patient.objects.filter(user=request.user)
    doctors = Doctor.objects.all()

    if not patient:
        return render(request, "book_appointment.html", {
            "patients": patients,
            "doctors": doctors,
            "error": "Patient profile not found."
        })

    if request.method == "POST":

        doctor_id = request.POST.get("doctor")
        appointment_date = request.POST.get("appointment_date")
        appointment_time = request.POST.get("appointment_time")
        reason = request.POST.get("reason")

        doctor = get_object_or_404(Doctor, id=doctor_id)

        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            reason=reason
        )

        return render(request, "book_appointment.html", {
            "patients": patients,
            "doctors": doctors,
            "success": "Appointment booked successfully!"
        })

    return render(request, "book_appointment.html", {
        "patients": patients,
        "doctors": doctors
    })


@login_required
def appointment_history(request):

    patient = Patient.objects.filter(user=request.user).first()

    if patient:
        appointments = Appointment.objects.filter(
            patient=patient
        ).order_by('-appointment_date')
    else:
        appointments = Appointment.objects.none()

    return render(request, "appointment_history.html", {
        "appointments": appointments
    })


# DOCTOR APPOINTMENTS
@login_required
def doctor_appointments(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    appointments = Appointment.objects.filter(
        doctor=doctor
    ).order_by('-appointment_date')

    return render(request, 'doctor_appointments.html', {
        'appointments': appointments
    })


# DOCTOR UPDATE APPOINTMENT STATUS
@login_required
def update_appointment_status(request, appointment_id):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        doctor=doctor
    )

    if request.method == 'POST':

        status = request.POST.get('status')

        if status in ['Confirmed', 'Cancelled']:
            appointment.status = status
            appointment.save()

    return redirect('doctor_appointments')


@login_required
@user_passes_test(staff_check)
def patient_appointment_report(request):

    appointments = Appointment.objects.all().order_by('-appointment_date')

    return render(request, 'patient_appointment_report.html', {
        'appointments': appointments
    })


@login_required
@user_passes_test(staff_check)
def appointment_statistics(request):

    total = Appointment.objects.count()
    pending = Appointment.objects.filter(status='Pending').count()
    confirmed = Appointment.objects.filter(status='Confirmed').count()
    cancelled = Appointment.objects.filter(status='Cancelled').count()

    context = {
        'total': total,
        'pending': pending,
        'confirmed': confirmed,
        'cancelled': cancelled,
        'chart_pending': pending,
        'chart_confirmed': confirmed,
        'chart_cancelled': cancelled,
    }

    return render(request, 'appointment_statistics.html', context)


@login_required
@user_passes_test(staff_check)
def admin_appointment_dashboard(request):

    appointments = Appointment.objects.all().order_by('-appointment_date')

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')

    if search:
        appointments = appointments.filter(
            models.Q(patient__name__icontains=search) |
            models.Q(doctor__name__icontains=search)
        )

    if status:
        appointments = appointments.filter(status=status)

    context = {
        'appointments': appointments,
        'search': search,
        'selected_status': status,
    }

    return render(request, 'admin_appointment_dashboard.html', context)


@login_required
@user_passes_test(staff_check)
@require_POST
def admin_update_appointment_status(request, appointment_id):

    appointment = get_object_or_404(Appointment, id=appointment_id)

    status = request.POST.get('status')

    if status in ['Confirmed', 'Cancelled']:
        appointment.status = status
        appointment.save()

    return redirect('admin_appointment_dashboard')


@login_required
@user_passes_test(staff_check)
def admin_edit_appointment(request, appointment_id):

    appointment = get_object_or_404(Appointment, id=appointment_id)

    patients = Patient.objects.all()
    doctors = Doctor.objects.all()

    if request.method == "POST":

        patient_id = request.POST.get('patient')
        doctor_id = request.POST.get('doctor')

        appointment.patient = get_object_or_404(
            Patient, id=patient_id
        )

        appointment.doctor = get_object_or_404(
            Doctor, id=doctor_id
        )

        appointment.appointment_date = request.POST.get('appointment_date')
        appointment.appointment_time = request.POST.get('appointment_time')
        appointment.reason = request.POST.get('reason')

        appointment.save()

        return redirect('admin_appointment_dashboard')

    context = {
        'appointment': appointment,
        'patients': patients,
        'doctors': doctors,
    }

    return render(request, 'admin_edit_appointment.html', context)


@login_required
@user_passes_test(staff_check)
@require_POST
def admin_delete_appointment(request, appointment_id):

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id
    )

    appointment.delete()

    return redirect('admin_appointment_dashboard')


@login_required
@require_POST
def cancel_patient_appointment(request, appointment_id):

    patient = Patient.objects.filter(user=request.user).first()

    if not patient:
        return redirect('appointment_history')

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        patient=patient
    )

    if appointment.status == 'Pending':
        appointment.status = 'Cancelled'
        appointment.save()

    return redirect('appointment_history')
