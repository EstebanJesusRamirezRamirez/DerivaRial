from django import forms
from django.core.validators import EmailValidator
from phonenumber_field.modelfields import PhoneNumberField

class CrearNuevoUsuario(forms.Form):
	display_name = forms.CharField(label="Nombre de la cuenta", max_length=100)

class AñadirDatosUsuario(forms.Form):
	nombres = forms.CharField()
	apellidos = forms.CharField()
	fecha_nacimiento = forms.DateField ()
	email = forms.EmailField ()
	validators=EmailValidator
	telefono = PhoneNumberField()
	registration_date = forms.DateTimeField()