from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm
from django.contrib.auth import get_user_model
from .models import Profile
import datetime


class LoginUserForm(AuthenticationForm):
    username = forms.CharField(label="Nom d'utilisateur", widget=forms.TextInput(attrs={'class': 'form-input'}))
    password = forms.CharField(label="Mot de passe", widget=forms.PasswordInput(attrs={'class': 'form-input'}))

class RegisterUserForm(UserCreationForm):
    username = forms.CharField(label="Nom d'utilisateur", widget=forms.TextInput(attrs={'class': 'form-input'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-input'}))
    password1 = forms.CharField(label="Mot de passe", widget=forms.PasswordInput(attrs={'class': 'form-input'}))
    password2 = forms.CharField(label="Confirmation", widget=forms.PasswordInput(attrs={'class': 'form-input'}))

    class Meta:
        model = get_user_model()
        fields = ['username', 'email', 'password1', 'password2']

class ProfileUserForm(forms.ModelForm):
    username = forms.CharField(disabled=True, label="Nom d'utilisateur", widget=forms.TextInput(attrs={'class': 'form-input'}))
    email = forms.EmailField(disabled=True, label="Email", widget=forms.EmailInput(attrs={'class': 'form-input'}))
    date_birth = forms.DateField(widget=forms.SelectDateWidget(years=range(1920, datetime.date.today().year+1)), required=False, label="Date de naissance")

    class Meta:
        model = Profile
        fields = ['photo', 'date_birth']
        widgets = {
            'photo': forms.ClearableFileInput(attrs={'class': 'form-input'}),
        }
class UserPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(label="Ancien mot de passe", widget=forms.PasswordInput(attrs={'class': 'form-input'}))
    new_password1 = forms.CharField(label="Nouveau mot de passe", widget=forms.PasswordInput(attrs={'class': 'form-input'}))
    new_password2 = forms.CharField(label="Confirmation", widget=forms.PasswordInput(attrs={'class': 'form-input'}))