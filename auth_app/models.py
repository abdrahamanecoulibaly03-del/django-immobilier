from django.db import models
from django.conf import settings
from django.db import models
from django.conf import settings

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    photo = models.ImageField(upload_to="users/%Y/%m/%d/", blank=True, null=True, verbose_name="Photo")
    date_birth = models.DateField(blank=True, null=True, verbose_name="Date de naissance")

    def __str__(self):
        return f"Profil de {self.user.username}"
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    photo = models.ImageField(upload_to="users/%Y/%m/%d/", blank=True, null=True, verbose_name="Photo")
    date_birth = models.DateField(blank=True, null=True, verbose_name="Date de naissance")

    def __str__(self):
        return f"Profil de {self.user.username}"


class User:
    pass