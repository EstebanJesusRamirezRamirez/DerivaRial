from django.shortcuts import render

# Create your views here.

from django.http import HttpRequest, HttpResponse

def LoginPage(request):
	return render(request, 'SitePages/1LoginPage.html', {})

def CreateAccount(request):
	return render(request, 'SitePages/2CreateAccount.html')

#URLs para TempTests
def TempTest1(request):
	return render(request, 'TempTests/TempTest1.html')