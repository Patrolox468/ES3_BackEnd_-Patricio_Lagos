from rest_framework import generics
from rest_framework.permissions import SAFE_METHODS, AllowAny, BasePermission
from .models import Categoria, Juego, Pedido
from .serializers import CategoriaSerializer, JuegoSerializer, PedidoSerializer


class StaffEscribe(BasePermission):
    """Leer: cualquiera. Modificar: solo staff."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


def juegos_visibles(request):
    juegos = Juego.objects.select_related("categoria")
    if request.user.is_authenticated and request.user.is_staff:
        return juegos
    return juegos.filter(disponible=True)


class CategoriaList(generics.ListAPIView):
    permission_classes = [AllowAny]
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class JuegoList(generics.ListAPIView):
    permission_classes = [AllowAny]
    serializer_class = JuegoSerializer

    def get_queryset(self):
        juegos = juegos_visibles(self.request)

        categoria = self.request.query_params.get("categoria", "")
        buscar = self.request.query_params.get("buscar", "").strip()

        if categoria.isdigit():
            juegos = juegos.filter(categoria_id=int(categoria))
        if buscar:
            juegos = juegos.filter(nombre__icontains=buscar)

        return juegos


class JuegoDetail(generics.RetrieveUpdateAPIView):
    permission_classes = [StaffEscribe]
    serializer_class = JuegoSerializer
    http_method_names = ["get", "patch", "head", "options"]

    def get_queryset(self):
        return juegos_visibles(self.request)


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