from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import api_views

urlpatterns = [
    path("categorias/", api_views.CategoriaList.as_view(), name="api_categorias"),
    path("juegos/", api_views.JuegoList.as_view(), name="api_juegos"),
    path("juegos/<int:pk>/", api_views.JuegoDetail.as_view(), name="api_juego"),
    path("token/", TokenObtainPairView.as_view(), name="token_obtener"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_renovar"),
    path("pedidos/", api_views.PedidoListCreate.as_view(), name="api_pedidos"),
    path("pedidos/<int:pk>/", api_views.PedidoDetail.as_view(), name="api_pedido"),
]