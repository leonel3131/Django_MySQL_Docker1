"""
Rutas principales del proyecto.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Panel de administración de Django
    path('admin/', admin.site.urls),
    # Rutas de la app 'escuela' (página de inicio)
    path('', include('escuela.urls')),
]
