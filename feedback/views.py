
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from patients.models import Patient
from doctors.models import Doctor
from .models import PatientFeedback, DoctorFeedback
from .forms import PatientFeedbackForm, DoctorFeedbackForm


@login_required
def patient_feedback(request):

    patient = Patient.objects.filter(user=request.user).first()

    if not patient:
        messages.error(request, "Patient profile not found.")
        return redirect('/')

    if request.method == 'POST':
        form = PatientFeedbackForm(request.POST)

        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.patient = patient
            feedback.save()

            messages.success(
                request,
                "Your feedback submitted successfully!"
            )
            return redirect('patient_feedback')

    else:
        form = PatientFeedbackForm()

    feedbacks = PatientFeedback.objects.filter(
        patient=patient
    ).order_by('-created_at')

    return render(request, 'feedback/patient_feedback.html', {
        'form': form,
        'feedbacks': feedbacks,
    })


@login_required
def doctor_feedback(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if not doctor:
        messages.error(request, "Doctor profile not found.")
        return redirect('/')

    if request.method == 'POST':
        form = DoctorFeedbackForm(request.POST)

        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.doctor = doctor
            feedback.save()

            messages.success(
                request,
                "Private patient note saved successfully!"
            )
            return redirect('doctor_feedback')

    else:
        form = DoctorFeedbackForm()

    feedbacks = DoctorFeedback.objects.filter(
        doctor=doctor
    ).order_by('-created_at')

    return render(request, 'feedback/doctor_feedback.html', {
        'form': form,
        'feedbacks': feedbacks,
    })


@login_required
def doctor_rating_history(request):

    doctor = Doctor.objects.filter(user=request.user).first()

    if not doctor:
        messages.error(request, "Doctor profile not found.")
        return redirect('/')

    feedbacks = PatientFeedback.objects.filter(
        doctor=doctor
    ).select_related('patient').order_by('-created_at')

    total_reviews = feedbacks.count()

    average_rating = feedbacks.aggregate(
        average=__import__('django.db.models', fromlist=['Avg']).Avg('rating')
    )['average'] or 0

    return render(request, 'feedback/doctor_rating_history.html', {
        'doctor': doctor,
        'feedbacks': feedbacks,
        'total_reviews': total_reviews,
        'average_rating': round(average_rating, 1),
    })
