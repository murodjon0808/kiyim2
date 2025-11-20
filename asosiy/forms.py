from django.contrib.auth.forms import UserCreationForm

from django import forms
from .models import *


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class LoginForm(forms.Form):
    username = forms.CharField(max_length=200)
    password=forms.CharField(widget=forms.PasswordInput)

class BuyurtmaForm(forms.ModelForm):
    class Meta:
        model = BuyurtmaModel
        fields = [ 'manzil', 'telefon', 'qabul_qiluvchi']

