from django import forms
from .models import AdmissionForm

class AdmissionApplicationForm(forms.ModelForm):
    class Meta:
        model = AdmissionForm
        fields = [
            'student_name',
            'date_of_birth',
            'applying_class',
            'gender',
            'father_name',
            'mother_name',
            'phone',
            'email',
            'address',
            'birth_certificate',
            'report_card',
            'photo',
        ]