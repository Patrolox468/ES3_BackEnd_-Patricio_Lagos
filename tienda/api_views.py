from rest_framework import generics
from .models import Categoria, Juego
from .serializers import CategoriaSerializer, JuegoSerializer


class CategoriaList(generics.ListAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class JuegoList(generics.ListAPIView):
    serializer_class = JuegoSerializer

    def get_queryset(self):
        juegos = Juego.objects.select_related("categoria").filter(disponible=True)

        categoria = self.request.query_params.get("categoria", "")
        buscar = self.request.query_params.get("buscar", "").strip()

        if categoria.isdigit():
            juegos = juegos.filter(categoria_id=int(categoria))
        if buscar:
            juegos = juegos.filter(nombre__icontains=buscar)

        return juegos


class JuegoDetail(generics.RetrieveAPIView):
    serializer_class = JuegoSerializer

    def get_queryset(self):
        return Juego.objects.select_related("categoria").filter(disponible=True)