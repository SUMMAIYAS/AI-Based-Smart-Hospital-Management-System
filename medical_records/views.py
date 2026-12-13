
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from .models import MedicalRecord


@login_required
def patient_medical_records(request):

    patient = Patient.objects.filter(user=request.user).first()

    if patient is None:
        return render(request, "medical_records/patient_records.html", {
            "records": [],
            "message": "Patient profile not found."
        })

    records = MedicalRecord.objects.filter(
        patient=patient
    ).order_by("-record_date")

    return render(request, "medical_records/patient_records.html", {
        "records": records
    })

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from patients.models import Patient
from .models import MedicalRecord


@login_required
def patient_medical_records(request):

    patient = Patient.objects.filter(user=request.user).first()

    if patient is None:
        return render(request, "medical_records/patient_records.html", {
            "records": [],
            "message": "Patient profile not found."
        })

    records = MedicalRecord.objects.filter(
        patient=patient
    ).order_by("-record_date")

    return render(request, "medical_records/patient_records.html", {
        "records": records
    })
