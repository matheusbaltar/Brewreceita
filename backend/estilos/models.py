from django.db import models


class estilos(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)

    class Meta:
        verbose_name = "Estilo de Cerveja"
        verbose_name_plural = "Estilos de Cerveja"

    def __str__(self):
        return self.nome
