from django.urls import path

from . import views
urlpatterns = [
    # Usar una cadena vacía para que sea la URL de inicio.
    path("", views.LoginPage),
    
    path("", views.index, name="index"),


    #Test paths
    path("", views.TempTest1),
]