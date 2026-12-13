
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

from appointments.models import Appointment
from patients.models import Patient


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            name = request.POST.get('name')
            age = request.POST.get('age')
            gender = request.POST.get('gender')
            phone = request.POST.get('phone')
            email = request.POST.get('email')
            address = request.POST.get('address')

            Patient.objects.create(
                user=user,
                name=name,
                age=age,
                gender=gender,
                phone=phone,
                email=email,
                address=address
            )

            login(request, user)
            return redirect('patient_dashboard')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            if user.is_staff or user.is_superuser:
                return render(request, 'login.html', {
                    'error': 'Please use the Admin Login.'
                })

            login(request, user)
            return redirect('patient_dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'login.html')


@login_required
def patient_dashboard(request):
    if request.user.is_staff or request.user.is_superuser:
        return redirect('/admin/')

    patient = Patient.objects.filter(user=request.user).first()

    if patient:
        appointments = Appointment.objects.filter(patient=patient)
    else:
        appointments = Appointment.objects.none()

    total_appointments = appointments.count()
    pending_appointments = appointments.filter(status='Pending').count()
    confirmed_appointments = appointments.filter(status='Confirmed').count()
    cancelled_appointments = appointments.filter(status='Cancelled').count()

    if total_appointments > 0:
        pending_width = (pending_appointments / total_appointments) * 100
        confirmed_width = (confirmed_appointments / total_appointments) * 100
        cancelled_width = (cancelled_appointments / total_appointments) * 100
    else:
        pending_width = 0
        confirmed_width = 0
        cancelled_width = 0

    recent_appointments = appointments.order_by('-appointment_date')[:5]

    context = {
        'patient': patient,
        'patient_photo': patient.photo if patient and patient.photo else None,
        
        'total_appointments': total_appointments,
        'pending_appointments': pending_appointments,
        'confirmed_appointments': confirmed_appointments,
        'cancelled_appointments': cancelled_appointments,
        'recent_appointments': recent_appointments,
        'pending_width': pending_width,
        'confirmed_width': confirmed_width,
        'cancelled_width': cancelled_width,
    }

    return render(request, 'patient_dashboard.html', context)


def logout_view(request):
    logout(request)
    return redirect('login')
