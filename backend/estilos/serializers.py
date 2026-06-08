from rest_framework import serializers
from .models import estilos


class estilosSerializer(serializers.ModelSerializer):
    class Meta:
        model = estilos
        fields = "__all__"
