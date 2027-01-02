from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from eventos.models import Sessao
from .models import Inscricao

@login_required
@require_POST
def realizar_inscricao(request, sessao_id):
    sessao = get_object_or_404(Sessao, pk=sessao_id)
    participante = request.user

    if Inscricao.objects.filter(
        participante=participante,
        sessao=sessao,
        status="CONFIRMADA"
    ).exists():
        messages.error(request, "Você já está inscrito nessa sessão.")

    elif sessao.status == "ATIVA":
        qtd_inscricoes = Inscricao.objects.filter(
            status="CONFIRMADA",
            sessao=sessao
        ).count()

        if qtd_inscricoes < sessao.vagas:
            Inscricao.objects.create(
                participante=participante,
                sessao=sessao
            )
            messages.success(request, "Inscrição realizada com sucesso!")
        else:
            messages.info(
                request,
                "Vagas esgotadas. Não foi possível realizar sua inscrição."
            )
    else:
        messages.warning(request, "Essa sessão foi cancelada!")

    return redirect(
        "eventos:detalhe_evento",
        evento_id=sessao.evento.id
    )

@login_required
def minhas_inscricoes(request):
    inscricoes = Inscricao.objects.filter(
        participante=request.user
    )

    return render(request, "inscricoes/minhas_inscricoes.html", {
        "inscricoes": inscricoes
    })

@login_required
@require_POST
def cancelar_inscricao(request, inscricao_id):
    inscricao = get_object_or_404(
        Inscricao,
        participante=request.user,
        status="CONFIRMADA",
        pk=inscricao_id
    )

    inscricao.status = "CANCELADA"
    inscricao.save()

    messages.success(request, "Sua inscrição foi cancelada!")

    return redirect("inscricoes:minhas_inscricoes")