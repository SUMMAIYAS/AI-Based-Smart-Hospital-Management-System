
from django import forms
from .models import PatientFeedback, DoctorFeedback


class PatientFeedbackForm(forms.ModelForm):
    class Meta:
        model = PatientFeedback
        fields = ['doctor', 'rating', 'comment']

        widgets = {
            'comment': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Write your feedback about the doctor...'
            }),
        }


class DoctorFeedbackForm(forms.ModelForm):
    class Meta:
        model = DoctorFeedback
        fields = ['patient', 'note']

        widgets = {
            'note': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Write a private note about the patient...'
            }),
        }
