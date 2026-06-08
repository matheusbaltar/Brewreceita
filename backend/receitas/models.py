from django.db import models
from estilos.models import estilos


class Receita(models.Model):
    nome = models.CharField(max_length=150)
    ibu = models.FloatField(null=True, blank=True)
    abv = models.FloatField(null=True, blank=True)
    malte = models.CharField(max_length=150)
    lupulo = models.CharField(max_length=150)
    fermento = models.CharField(max_length=150)
    estilo = models.ForeignKey(estilos, on_delete=models.SET_NULL, null=True, blank=True, related_name="receitas",)

    class Meta:
        verbose_name = "Receita"
        verbose_name_plural = "Receitas"

    def __str__(self):
        return self.nome
