
from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.doctor_login, name='doctor_login'),

    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),

   path(
    'change-password/',
    views.doctor_change_password,
    name='doctor_change_password'
),

    path(
        'medical-records/',
        views.doctor_medical_records,
        name='doctor_medical_records'
    ),

    path(
        'add-medical-record/',
        views.add_medical_record,
        name='add_medical_record'
    ),

    # Doctor Profile
    path(
        'profile/',
        views.doctor_profile,
        name='doctor_profile'
    ),

    # Edit Doctor Profile
    path(
        'edit-profile/',
        views.edit_doctor_profile,
        name='edit_doctor_profile'
    ),
]
