from rest_framework import serializers
from .models import Receita
from estilos.serializers import estilosSerializer


class ReceitaSerializer(serializers.ModelSerializer):
    estilo_detalhe = estilosSerializer(source="estilo", read_only=True)

    class Meta:
        model = Receita
        fields = ["id", "nome", "ibu", "abv", "malte", "lupulo", "fermento", "estilo", "estilo_detalhe"]
