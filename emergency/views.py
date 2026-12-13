
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from .models import EmergencyRequest, Ambulance


@login_required
def emergency_request(request):

    patient = Patient.objects.filter(user=request.user).first()

    if not patient:
        return render(request, "emergency.html", {
            "error": "Patient profile not found."
        })

    if request.method == "POST":

        emergency_type = request.POST.get("emergency_type")
        location = request.POST.get("location")
        description = request.POST.get("description")

        EmergencyRequest.objects.create(
            patient=patient,
            emergency_type=emergency_type,
            location=location,
            description=description
        )

        return render(request, "emergency.html", {
            "success": "Emergency request submitted successfully!"
        })

    return render(request, "emergency.html")


@login_required
def emergency_dashboard(request):

    total_requests = EmergencyRequest.objects.count()

    pending_requests = EmergencyRequest.objects.filter(
        status='Pending'
    ).count()

    dispatched_requests = EmergencyRequest.objects.filter(
        status='Dispatched'
    ).count()

    completed_requests = EmergencyRequest.objects.filter(
        status='Completed'
    ).count()

    total_ambulances = Ambulance.objects.count()

    available_ambulances = Ambulance.objects.filter(
        availability='Available'
    ).count()

    on_duty_ambulances = Ambulance.objects.filter(
        availability='On Duty'
    ).count()

    context = {
        'total_requests': total_requests,
        'pending_requests': pending_requests,
        'dispatched_requests': dispatched_requests,
        'completed_requests': completed_requests,
        'total_ambulances': total_ambulances,
        'available_ambulances': available_ambulances,
        'on_duty_ambulances': on_duty_ambulances,
    }

    return render(request, 'emergency_dashboard.html', context)

@login_required
def emergency_history(request):

    patient = Patient.objects.filter(user=request.user).first()

    if not patient:
        return render(request, "emergency_history.html", {
            "error": "Patient profile not found."
        })

    emergency_requests = EmergencyRequest.objects.filter(
        patient=patient
    ).order_by('-request_date')

    return render(request, "emergency_history.html", {
        "emergency_requests": emergency_requests
    })

