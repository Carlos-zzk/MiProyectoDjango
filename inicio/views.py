from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def inicio(request):
    return HttpResponse("¡Bienvenido a la página de inicio!😶‍🌫️")

def perro(request):
    return HttpResponse("Guau guau")

def gato(request):
    return HttpResponse("Miau miau")
