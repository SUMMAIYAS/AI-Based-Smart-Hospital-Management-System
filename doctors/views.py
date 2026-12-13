from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg
from django.contrib import messages

from .models import Doctor
from appointments.models import Appointment
from medical_records.models import MedicalRecord
from patients.models import Patient
from feedback.models import PatientFeedback


@login_required
def doctor_dashboard(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    doctors = Doctor.objects.filter(id=doctor.id)
    appointments = Appointment.objects.filter(doctor=doctor)

    total_doctors = 1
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

    feedbacks = PatientFeedback.objects.filter(doctor=doctor)
    total_reviews = feedbacks.count()

    average_rating = feedbacks.aggregate(
        average=Avg('rating')
    )['average'] or 0

    context = {
        'doctors': doctors,
        'total_doctors': total_doctors,
        'total_appointments': total_appointments,
        'pending_appointments': pending_appointments,
        'confirmed_appointments': confirmed_appointments,
        'cancelled_appointments': cancelled_appointments,
        'total_reviews': total_reviews,
        'average_rating': round(average_rating, 1),
    }

    return render(request, 'doctor_dashboard.html', context)


def doctor_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            doctor = Doctor.objects.filter(user=user).first()

            if doctor:
                login(request, user)
                return redirect('doctor_dashboard')

        return render(request, 'doctor_login.html', {
            'error': 'Invalid doctor username or password.'
        })

    return render(request, 'doctor_login.html')


@login_required
def doctor_appointment_summary(request):

    doctors = Doctor.objects.annotate(
        appointment_count=Count('appointment')
    )

    return render(request, 'doctor_appointment_summary.html', {
        'doctors': doctors
    })


@login_required
def doctor_medical_records(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    records = MedicalRecord.objects.filter(
        doctor=doctor
    ).select_related('patient').order_by('-record_date')

    return render(request, 'doctor_medical_records.html', {
        'records': records
    })


@login_required
def add_medical_record(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    patients = Patient.objects.all()

    if request.method == "POST":

        patient_id = request.POST.get("patient")
        diagnosis = request.POST.get("diagnosis")
        treatment = request.POST.get("treatment")

        patient = Patient.objects.get(id=patient_id)

        MedicalRecord.objects.create(
            patient=patient,
            doctor=doctor,
            diagnosis=diagnosis,
            treatment=treatment
        )

        return redirect('doctor_medical_records')

    return render(request, 'add_medical_record.html', {
        'patients': patients
    })


# VIEW DOCTOR PROFILE
@login_required
def doctor_profile(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    return render(request, 'doctor_profile.html', {
        'doctor': doctor
    })


# EDIT DOCTOR PROFILE
@login_required
def edit_doctor_profile(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    if request.method == "POST":

        doctor.name = request.POST.get('name', '').strip()
        doctor.specialization = request.POST.get('specialization', '').strip()
        doctor.qualification = request.POST.get('qualification', '').strip()
        doctor.experience = request.POST.get('experience')
        doctor.phone = request.POST.get('phone', '').strip()
        doctor.email = request.POST.get('email', '').strip()
        doctor.address = request.POST.get('address', '').strip()

        if not all([
            doctor.name,
            doctor.specialization,
            doctor.qualification,
            doctor.experience,
            doctor.phone,
            doctor.email,
            doctor.address
        ]):
            messages.error(request, "Please fill in all fields.")

        else:
            try:
                doctor.experience = int(doctor.experience)

                if doctor.experience < 0:
                    raise ValueError

                doctor.save()

                messages.success(
                    request,
                    "Doctor profile updated successfully!"
                )

                return redirect('doctor_profile')

            except (ValueError, TypeError):
                messages.error(
                    request,
                    "Please enter a valid experience."
                )

    return render(request, 'edit_doctor_profile.html', {
        'doctor': doctor
    })
# DOCTOR CHANGE PASSWORD
@login_required
def doctor_change_password(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if doctor is None:
        return redirect('doctor_login')

    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)

            messages.success(
                request,
                "Your password has been changed successfully!"
            )

            return redirect('doctor_dashboard')

    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'doctor_change_password.html', {
        'form': form
    })
