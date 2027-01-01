from django.urls import path
from . import views

app_name = "eventos"

urlpatterns = [
    path("", views.lista_eventos, name="lista_eventos"),
    path("<int:evento_id>/", views.detalhe_evento, name="detalhe_evento"),
]