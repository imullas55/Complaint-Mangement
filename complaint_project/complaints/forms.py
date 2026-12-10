from django import forms
from .models import Complaint
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class ComplaintForm(forms.ModelForm):

    class Meta:
        model = Complaint

        fields = [
            'name',
            'email',
            'subject',
            'category',
            'description',
        ]

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 5
            }),
        }

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]