from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect
urlpatterns = [
    path('', lambda request: redirect('biens/')),  # redirection vers l'application biens
    path('admin/', admin.site.urls),
    path('biens/', include('biens.urls')),
    path('auth/', include('auth_app.urls', namespace='auth_app')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)