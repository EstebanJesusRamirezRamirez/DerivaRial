from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import EmailValidator
from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.

class Usuario(models.Model):
	display_name = models.CharField(max_length=100, blank=True, null=True, unique=True)


class datos_usuario(models.Model):
	usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
	nombres = models.CharField(max_length=100)
	apellidos = models.CharField(max_length=100)
	fecha_nacimiento = models.DateField (default="YYYY/MM/DD")
	email = models.EmailField ()
	validators=EmailValidator
	telefono = PhoneNumberField(blank=True)
	registration_date = models.DateTimeField(auto_now=True)

class RecInf(models.Model):
	registration_date = models.DateTimeField(auto_now_add=True)

class ri_tema(models.Model):
	recinf = models.ForeignKey(RecInf, on_delete=models.CASCADE)

class Cuestionario(models.Model):
	registration_date = models.DateTimeField(auto_now_add=True)

class qz_inciso(models.Model):
	cuestionario = models.ForeignKey(Cuestionario, on_delete=models.CASCADE)