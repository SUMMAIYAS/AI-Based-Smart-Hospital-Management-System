
from django.db import models
from patients.models import Patient


class EmergencyRequest(models.Model):

    EMERGENCY_TYPES = [
        ('Accident', 'Accident'),
        ('Heart Problem', 'Heart Problem'),
        ('Breathing Problem', 'Breathing Problem'),
        ('Severe Injury', 'Severe Injury'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Dispatched', 'Dispatched'),
        ('Completed', 'Completed'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    ambulance = models.ForeignKey(
    'Ambulance',
    on_delete=models.SET_NULL,
    null=True,
    blank=True
)
    emergency_type = models.CharField(max_length=50, choices=EMERGENCY_TYPES)
    location = models.TextField()
    description = models.TextField()
    request_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return f"{self.patient.name} - {self.emergency_type}"


class Ambulance(models.Model):

    ambulance_number = models.CharField(max_length=20, unique=True)
    driver_name = models.CharField(max_length=100)
    driver_phone = models.CharField(max_length=15)

    availability = models.CharField(
        max_length=20,
        choices=[
            ('Available', 'Available'),
            ('On Duty', 'On Duty'),
        ],
        default='Available'
    )

    def __str__(self):
        return self.ambulance_number
