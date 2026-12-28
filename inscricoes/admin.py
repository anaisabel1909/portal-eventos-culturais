from django.contrib import admin
from .models import Inscricao

@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ('participante', 'sessao', 'data_inscricao', 'status')
    list_filter = ('sessao', 'status', 'data_inscricao')
    search_fields = ('participante__username', 'sessao__evento__titulo')
