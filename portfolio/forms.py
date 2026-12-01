from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['visitor_name', 'visitor_email', 'subject', 'message']
        widgets = {
            'visitor_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Nama Anda'
            }),
            'visitor_email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'Email Anda'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Subjek pesan'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 5,
                'placeholder': 'Tulis pesan Anda'
            }),
        }
