from django import forms
from .models import User

class UserForm(forms.Form):
    username = forms.CharField(
        max_length = 255,
        label="Login",
        widget=forms.TextInput(attrs={'placeholder': 'Digite seu login', 'class': 'form-control'})
        )
    password = forms.CharField(
    
        widget= forms.PasswordInput(attrs={'placeholder': 'Digite sua senha', 'class': 'form-control'})
    )
    # class Meta:
    #     model = User
    #     fields = ['username', 'password']
    #     widgets = {
    #         'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Digite seu login'}),
    #         'password': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Digite sua senha'})
    #     }