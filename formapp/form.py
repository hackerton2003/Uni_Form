from django import forms
from .models import user

class createForm(forms.ModelForm):
    class Meta:
        model = user
        fields = '__all__'
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'form_iv_year': forms.NumberInput(attrs={'min': '1900'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }
