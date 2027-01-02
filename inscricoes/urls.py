from django.urls import path
from . import views

app_name = "inscricoes"

urlpatterns = [
    path(
        "<int:sessao_id>/realizar/",
        views.realizar_inscricao,
        name="realizar_inscricao"
    ),
    path(
        "minhas-inscricoes/",
        views.minhas_inscricoes,
        name="minhas_inscricoes"
    ),
    path(
        "<int:inscricao_id>/cancelar/",
        views.cancelar_inscricao,
        name="cancelar_inscricao"
    )
]