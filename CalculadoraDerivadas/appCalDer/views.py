from django.shortcuts import render
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from .models import Usuario, datos_usuario
from .forms import CrearNuevoUsuario, AñadirDatosUsuario

# Create your views here.

from django.http import HttpRequest, HttpResponse

#Login/Create Account URLs
def LoginPage(request):
	return render(request, 'appCalDer/PageSet1/1LoginPage.html', {})

def base(response):
	return render(response, 'appCalDer/BaseTemplates/0a_BaseTemplate_A.html', {})

def CreateAccount(response):
	if response.method == 'POST':
		form = CrearNuevoUsuario(response.POST)
		if form.is_valid():
			dn = form.cleaned_data['display_name']
			u = Usuario(display_name=dn)
			u.save()
		return HttpResponseRedirect(reverse('MainPage', args=[u.display_name]))
	else:
		form = CrearNuevoUsuario()

	return render(response, 'appCalDer/PageSet1/2CreateAccount.html', {'form': form})

#Actual Site URLs

def MainPage(request, display_name):
	u = Usuario.objects.get(display_name=display_name)
	return render(request, 'appCalDer/PageSet2/A_MainPage.html', {"u": u})

#URLs para TempTests
def TempTest1(request):
	return render(request, 'appCalDer/TempTests/TempTest1.html')