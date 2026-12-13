
from django.urls import path
from . import views

urlpatterns = [
    path("my-records/", views.patient_medical_records, name="patient_medical_records"),
]
