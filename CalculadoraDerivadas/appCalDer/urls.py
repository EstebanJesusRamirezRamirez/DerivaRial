from django.urls import path

from . import views
urlpatterns = [
    # Usar una cadena vacía para que sea la URL de inicio.
    path("", views.LoginPage, name="LoginPage"),

    path("CreateAccount/", views.CreateAccount, name="CreateAccount"),
    
    


    #Test paths
    path("", views.TempTest1),
]