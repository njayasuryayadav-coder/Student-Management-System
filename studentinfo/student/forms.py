from django import forms
from .models import studentdetails

class StudentDetailsForm(forms.ModelForm):
    class Meta:
        model = studentdetails
        fields = ['sId', 'sName', 'phone', 'email', 'branch', 'section', 'address', 'j_marks', 'dn_marks', 'wd_marks', 'db_marks', 'p_marks']

        widgets = {
            'sId': forms.NumberInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;'}),
            'sName': forms.TextInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;'}),
            'phone': forms.TextInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;'}),
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;'}),
            'branch': forms.TextInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;'}),
            'section': forms.TextInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;'}),
            'address': forms.Textarea(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 300px;', 'rows': 2}),
            'j_marks': forms.NumberInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 150px;'}),
            'dn_marks': forms.NumberInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 150px;'}),
            'wd_marks': forms.NumberInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 150px;'}),
            'db_marks': forms.NumberInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 150px;'}),
            'p_marks': forms.NumberInput(attrs={'class': 'form-control form-control-sm', 'style': 'max-width: 150px;'}),
        }