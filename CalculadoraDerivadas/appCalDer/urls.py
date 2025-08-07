from django.urls import path

from . import views
urlpatterns = [
	# Usar una cadena vacía para que sea la URL de inicio.
    
	#Login/Create Account URLs
 	path("", views.LoginPage, name="LoginPage"),
    path("", views.baseA, name="baseA"),

	path("CreateAccount/", views.CreateAccount, name="CreateAccount"),
	path("CreateAccount/", views.baseA, name="baseA"),


	#Actual Site URLs

	
	path("MainPage/<str:display_name>", views.MainPage, name="MainPage"),
	path("MainPage/<str:display_name>", views.baseB, name="baseB"),
    
	path("MainPage/<str:display_name>/Calculator", views.Calculator, name="Calculator"),
    


	#Test paths
	path("", views.TempTest1),
]