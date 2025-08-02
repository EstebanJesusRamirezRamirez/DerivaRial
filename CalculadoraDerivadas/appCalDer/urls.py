from django.urls import path

from . import views
urlpatterns = [
    # Usar una cadena vacía para que sea la URL de inicio.
    path("", views.TempTest1),
    path("", views.index, name="index")
]