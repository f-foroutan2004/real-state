from django import forms
from .models import PropertyRequest


class PropertyRequestForm(forms.ModelForm):

    class Meta:
        model = PropertyRequest
        fields = ['visit_date', 'message']

        labels = {
            'visit_date': 'تاریخ و ساعت پیشنهادی بازدید',
            'message': 'پیام به مشاور',
        }

        widgets = {
            'visit_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
            'message': forms.Textarea(
                attrs={'rows': 4, 'placeholder': 'پیام خود را بنویسید...'}
            ),
        }