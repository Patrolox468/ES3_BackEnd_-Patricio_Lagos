from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.catalogo, name="catalogo"),
    path("juego/<int:juego_id>/", views.detalle, name="detalle"),
    path("comprobante/<str:codigo>/", views.comprobante, name="comprobante"),
    path("registro/", views.registro, name="registro"),
    path("login/", auth_views.LoginView.as_view(template_name="tienda/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("mis-pedidos/", views.mis_pedidos, name="mis_pedidos"),
]