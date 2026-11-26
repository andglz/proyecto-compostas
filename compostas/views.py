from django.shortcuts import render
from .models import Consejo

def inicio(request):
    return render(request, "inicio.html")

def consejos(request):
    lista_consejos = Consejo.objects.all()
    return render(request, "consejos.html", {"consejos": lista_consejos})
