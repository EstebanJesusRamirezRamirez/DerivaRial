from django.urls import path

from . import views
urlpatterns = [
	# Usar una cadena vacía para que sea la URL de inicio.
    
	#Login/Create Account URLs
 	path("", views.LoginPage, name="LoginPage"),
    path("", views.base, name="base"),

	path("CreateAccount/", views.CreateAccount, name="CreateAccount"),
	path("CreateAccount/", views.base, name="base"),


	#Actual Site URLs

	
	path("MainPage/<str:display_name>", views.MainPage, name="MainPage"),
	path("MainPage/<str:display_name>", views.base, name="base"),
    

    


	#Test paths
	path("", views.TempTest1),
]