from django.contrib import admin
from .models import Evento, Sessao

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'status')
    list_filter = ('status', 'categoria')
    search_fields = ('titulo', 'categoria', 'descricao')

@admin.register(Sessao)
class SessaoAdmin(admin.ModelAdmin):
    list_display = ('evento', 'data', 'horario', 'local', 'vagas')
    list_filter = ('evento', 'data', 'local')
    search_fields = ('evento__titulo', 'local')