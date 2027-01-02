from django.shortcuts import render, get_object_or_404
from .models import Evento
from inscricoes.models import Inscricao

def lista_eventos(request):
    eventos = Evento.objects.filter(status="PUBLICADO")

    return render(request, "eventos/lista.html", {
        "eventos": eventos
    })

def detalhe_evento(request, evento_id):
    evento = get_object_or_404(Evento, pk=evento_id)

    sessoes = evento.sessao_set.all()

    sessoes_inscritas = []

    if request.user.is_authenticated:
        inscricoes_usuario = Inscricao.objects.filter(
            participante = request.user,
            status="CONFIRMADA",
            sessao__evento=evento
        )

        sessoes_inscritas = inscricoes_usuario.values_list(
            "sessao_id",
            flat=True
        )

    return render(request, "eventos/detalhe.html", {
        "evento": evento,
        "sessoes": sessoes,
        "sessoes_inscritas": sessoes_inscritas
    })