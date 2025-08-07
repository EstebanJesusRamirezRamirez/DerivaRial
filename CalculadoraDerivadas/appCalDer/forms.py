from django import forms
from django.core.validators import EmailValidator

class CrearNuevoUsuario(forms.Form):
	display_name = forms.CharField(max_length=100, label="Nombre de la cuenta")

class AñadirDatosUsuario(forms.Form):
	nombres = forms.CharField(
		max_length=100,
		widget=forms.TextInput(attrs={"placeholder":"Nombres"}))
	apellidos = forms.CharField(
		max_length=100,
		widget=forms.TextInput(attrs={"placeholder":"Apellidos"}))
	fecha_nacimiento = forms.DateField (
		widget=forms.DateInput(format="%d/%m/%Y",
        attrs={'type': 'date'}))
	email = forms.EmailField (
		widget=forms.TextInput(attrs={"placeholder":"Correo Electrónico"}))
	validators=EmailValidator
	contraseña = forms.CharField (
		max_length=100,
		widget=forms.TextInput(attrs={"placeholder":"Contraseña"}))

class LoginForm(forms.Form):
    display_name = forms.CharField(max_length=100, label="Nombre de la cuenta")
    contraseña = forms.CharField(widget=forms.PasswordInput, label="Contraseña")