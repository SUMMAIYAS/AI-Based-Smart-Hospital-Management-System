from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_appointment, name='book_appointment'),

    path('history/', views.appointment_history, name='appointment_history'),

    path('doctor-appointments/', views.doctor_appointments, name='doctor_appointments'),

    path('update-status/<int:appointment_id>/', views.update_appointment_status, name='update_appointment_status'),

    path('patient-report/', views.patient_appointment_report, name='patient_appointment_report'),

    path('statistics/', views.appointment_statistics, name='appointment_statistics'),

    path('admin-dashboard/', views.admin_appointment_dashboard, name='admin_appointment_dashboard'),

    path('admin-update-status/<int:appointment_id>/', views.admin_update_appointment_status, name='admin_update_appointment_status'),

    path('admin-edit/<int:appointment_id>/', views.admin_edit_appointment, name='admin_edit_appointment'),

    path('admin-delete/<int:appointment_id>/', views.admin_delete_appointment, name='admin_delete_appointment'),

    path('cancel/<int:appointment_id>/', views.cancel_patient_appointment, name='cancel_patient_appointment'),
]