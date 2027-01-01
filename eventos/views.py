from django.shortcuts import render, get_object_or_404
from .models import Evento

def lista_eventos(request):
    eventos = Evento.objects.filter(status="PUBLICADO")

    return render(request, "eventos/lista.html", {
        "eventos": eventos
    })

def detalhe_evento(request, evento_id):
    evento = get_object_or_404(Evento, pk=evento_id)

    sessoes = evento.sessao_set.filter(status="ATIVA")

    return render(request, "eventos/detalhe.html", {
        "evento": evento,
        "sessoes": sessoes
    })