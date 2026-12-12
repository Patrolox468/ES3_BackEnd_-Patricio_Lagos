from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Categoria, Juego, Pedido
from .serializers import CategoriaSerializer, JuegoSerializer, PedidoSerializer


class CategoriaList(generics.ListAPIView):
    permission_classes = [AllowAny]
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class JuegoList(generics.ListAPIView):
    permission_classes = [AllowAny]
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
    permission_classes = [AllowAny]
    serializer_class = JuegoSerializer

    def get_queryset(self):
        return Juego.objects.select_related("categoria").filter(disponible=True)


class PedidoListCreate(generics.ListCreateAPIView):
    serializer_class = PedidoSerializer

    def get_queryset(self):
        return (
            Pedido.objects.filter(usuario=self.request.user)
            .select_related("juego")
            .order_by("-fecha")
        )


class PedidoDetail(generics.RetrieveAPIView):
    serializer_class = PedidoSerializer

    def get_queryset(self):
        return Pedido.objects.filter(usuario=self.request.user)