from rest_framework import viewsets
from .models import estilos
from .serializers import estilosSerializer


class estilosViewSet(viewsets.ModelViewSet):
    queryset = estilos.objects.all()
    serializer_class = estilosSerializer
