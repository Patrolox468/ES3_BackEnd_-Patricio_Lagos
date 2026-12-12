from django.urls import path
from . import api_views

urlpatterns = [
    path("categorias/", api_views.CategoriaList.as_view(), name="api_categorias"),
    path("juegos/", api_views.JuegoList.as_view(), name="api_juegos"),
    path("juegos/<int:pk>/", api_views.JuegoDetail.as_view(), name="api_juego"),
]