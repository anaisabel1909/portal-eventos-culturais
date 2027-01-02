from django.db import models
from django.db.models import Q
from django.conf import settings
from eventos.models import Sessao
class Inscricao(models.Model):
    class Status(models.TextChoices):
        CONFIRMADA = "CONFIRMADA", "Confirmada"
        CANCELADA = "CANCELADA", "Cancelada"

    participante = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    sessao = models.ForeignKey(Sessao, on_delete=models.CASCADE)
    data_inscricao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.CONFIRMADA)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["participante", "sessao"],
                condition=Q(status="CONFIRMADA"),
                name="unique_active_subscription"
            )
        ]
    def __str__(self):
        return f"{self.participante.username} — {self.sessao}"