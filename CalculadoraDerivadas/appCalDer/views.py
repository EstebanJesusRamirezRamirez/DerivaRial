from django.shortcuts import render
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from .models import Usuario, datos_usuario
from .forms import CrearNuevoUsuario, AñadirDatosUsuario, LoginForm
from sympy import *
# Create your views here.

from django.http import HttpRequest, HttpResponse

#Login/Create Account URLs
def LoginPage(request):
	form3= LoginForm(request.POST)
	if form3.is_valid():
		display_name = form3.cleaned_data['display_name']
		contraseña = form3.cleaned_data['contraseña']
		try:
			usuario = Usuario.objects.get(display_name=display_name)
			datos = datos_usuario.objects.get(usuario=usuario)
			if datos.contraseña == contraseña:
				return HttpResponseRedirect(reverse("MainPage", args=[usuario.display_name]))
			else:
				form3.add_error('contraseña', 'Contraseña incorrecta.')
		except (Usuario.DoesNotExist, datos_usuario.DoesNotExist):
			form3.add_error('display_name', 'El usuario no existe.')
	else:
		form3 = LoginForm()
	return render(request, 'registration/login.html', {'form3': form3})

def baseA(response):
	return render(response, 'appCalDer/BaseTemplates/0a_BaseTemplate_A.html', {})

def CreateAccount(response):
	if response.method == 'POST':
		form1 = CrearNuevoUsuario(response.POST)
		form2 = AñadirDatosUsuario(response.POST)
		if form1.is_valid() and form2.is_valid():
			#Guardar Usuario
			dn = form1.cleaned_data['display_name']
			u = Usuario.objects.create(display_name=dn)
			#Guardar Datos de Usuario
			datos = form2.cleaned_data
			datos_usuario.objects.create(
				usuario=u,
				nombres=datos['nombres'],
				apellidos=datos['apellidos'],
				fecha_nacimiento=datos['fecha_nacimiento'],
				email=datos['email'],
				contraseña=datos['contraseña']
			)
			return HttpResponseRedirect(reverse('MainPage', args=[u.display_name]))
	else:
		form1 = CrearNuevoUsuario()
		form2 = AñadirDatosUsuario()
	return render(response, 'appCalDer/PageSet1/2CreateAccount.html', {'form1': form1, 'form2': form2})

#Actual Site URLs

def MainPage(request, display_name):
	u = Usuario.objects.get(display_name=display_name)
	return render(request, 'appCalDer/PageSet2/A_MainPage.html', {"u": u})

def baseB(response):
	return render(response, 'appCalDer/BaseTemplates/0b_BaseTemplate_B.html', {})

#def Calculator(response, display_name):
#	if response.method == 'POST':
#	u = Usuario.objects.get(display_name=display_name)
#	return render(response, 'appCalDer/PageSet2/B_Calculator.html', {"u": u})

def Calculator(response, display_name):
	if response.method == 'POST':
		form1 = CrearNuevoUsuario()
	u = Usuario.objects.get(display_name=display_name)
	return render(response, 'appCalDer/PageSet2/B_Calculator.html', {"u": u})

#URLs para TempTests
def TempTest1(request):
	return render(request, 'appCalDer/TempTests/TempTest1.html')