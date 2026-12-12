from rest_framework import generics
from .models import Categoria, Juego
from .serializers import CategoriaSerializer, JuegoSerializer


class CategoriaList(generics.ListAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class JuegoList(generics.ListAPIView):
    serializer_class = JuegoSerializer

    def get_queryset(self):
        return Juego.objects.select_related("categoria").filter(disponible=True)


class JuegoDetail(generics.RetrieveAPIView):
    serializer_class = JuegoSerializer

    def get_queryset(self):
        return Juego.objects.select_related("categoria").filter(disponible=True)