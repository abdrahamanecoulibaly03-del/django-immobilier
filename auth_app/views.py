from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from .forms import LoginUserForm
from django.contrib.auth import login, authenticate, get_user_model
from .forms import LoginUserForm, RegisterUserForm
from django.views.generic import CreateView
from .forms import RegisterUserForm
from django.views.generic import UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import ProfileUserForm
from django.contrib.auth.views import PasswordChangeView

from .forms import UserPasswordChangeForm
from django.conf import settings  # <-- AJOUTER CET IMPORT
from .models import Profile
from django.views.decorators.csrf import csrf_protect
from django.utils.decorators import method_decorator

@method_decorator(csrf_protect, name='dispatch')


class LoginUser(LoginView):
    form_class = LoginUserForm
    template_name = 'auth_app/login.html'
    extra_context = {'title': "Authentification"}

    def get_success_url(self):
        return reverse_lazy('home')
class UserPasswordChange(PasswordChangeView):
    form_class = UserPasswordChangeForm
    template_name = 'auth_app/password_change_form.html'
    success_url = reverse_lazy('auth_app:password_change_done')
    extra_context = {'title': "Changement de mot de passe"}


class Profilesss:
    pass


class ProfileUser(LoginRequiredMixin, UpdateView):
    model = Profilesss
    form_class = ProfileUserForm
    template_name = 'auth_app/profile.html'
    extra_context = {'title': "Profil utilisateur", 'default_image': settings.DEFAULT_USER_IMAGE}

    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return profile

    def get_success_url(self):
        return reverse_lazy('auth_app:profile')

class RegisterUser(CreateView):
    form_class = RegisterUserForm
    template_name = 'auth_app/register.html'
    extra_context = {'title': "Inscription"}
    success_url = reverse_lazy('auth_app:login')

class ProfileUser(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileUserForm
    template_name = 'auth_app/profile.html'
    extra_context = {'title': "Profil utilisateur", 'default_image': settings.DEFAULT_USER_IMAGE}

    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return profile

    def get_success_url(self):
        return reverse_lazy('auth_app:profile')

def register(request):
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            return redirect('auth_app:login')
    else:
        form = RegisterUserForm()
    return render(request, 'auth_app/register.html', {'form': form})