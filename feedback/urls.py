
from django.urls import path
from . import views

urlpatterns = [
    path('patient/', views.patient_feedback, name='patient_feedback'),

    path('doctor/', views.doctor_feedback, name='doctor_feedback'),

    path(
        'doctor-rating-history/',
        views.doctor_rating_history,
        name='doctor_rating_history'
    ),
]
