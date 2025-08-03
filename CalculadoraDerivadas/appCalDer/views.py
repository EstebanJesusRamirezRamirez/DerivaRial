from django.shortcuts import render

# Create your views here.

from django.http import HttpRequest, HttpResponse

def index(request: HttpRequest) -> HttpResponse:
	return HttpResponse("¡Hola, mundo!")

def LoginPage(request):
	return render(request, 'LoginPage.html')



#URLs para TempTests
def TempTest1(request):
	return render(request, 'TempTests/TempTest1.html')