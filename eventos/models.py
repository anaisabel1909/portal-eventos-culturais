from django.db import models

class Evento(models.Model):
    class Status(models.TextChoices):
        PUBLICADO = "PUBLICADO", "Publicado"
        CANCELADO = "CANCELADO", "Cancelado"

    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    categoria = models.CharField(max_length=100)
    imagem = models.ImageField(upload_to='eventos/', blank=True, null=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.PUBLICADO)

    def __str__(self):
         return self.titulo

class Sessao(models.Model):
    class Status(models.TextChoices):
            ATIVA = "ATIVA", "Ativa"
            CANCELADA = "CANCELADA", "Cancelada"

    evento = models.ForeignKey(Evento, on_delete=models.CASCADE)
    data = models.DateField()
    horario = models.TimeField()
    local = models.CharField(max_length=100)
    vagas = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=Status.choices, default = Status.ATIVA)

    def __str__(self):
        return f"{self.evento.titulo} — {self.data} às {self.horario} ({self.local})"
         