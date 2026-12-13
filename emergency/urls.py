
from django.urls import path
from . import views

urlpatterns = [
    path('', views.emergency_request, name='emergency_request'),
    path('dashboard/', views.emergency_dashboard, name='emergency_dashboard'),
    path('history/', views.emergency_history, name='emergency_history'),
]
