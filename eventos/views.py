from django.shortcuts import render
from .models import Evento

def lista_eventos(request):
    eventos = Evento.objects.filter(status="PUBLICADO")

    return render(request, "eventos/lista.html", {
        "eventos": eventos
    })
