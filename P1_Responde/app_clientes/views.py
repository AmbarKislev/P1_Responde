from django.shortcuts import render, HttpResponse

# Create your views here.
def inicio (request):
    return HttpResponse ('<h1>Hola Ambar Mercado 5J</h1>')