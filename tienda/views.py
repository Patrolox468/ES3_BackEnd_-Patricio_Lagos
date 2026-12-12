from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import render, get_object_or_404, redirect
from .forms import PedidoForm, RegistroForm
from .models import Categoria, Juego, Pedido


def detalle(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id, disponible=True)
    form = PedidoForm(juego=juego)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        if juego.stock > 0:
            form = PedidoForm(request.POST, juego=juego)
            if form.is_valid():
                pedido = form.save(commit=False)
                pedido.juego = juego
                pedido.usuario = request.user
                pedido.nombre = request.user.get_full_name() or request.user.username
                pedido.correo = request.user.email
                pedido.save()
                juego.stock -= pedido.cantidad
                juego.save()
                return redirect("comprobante", codigo=pedido.codigo)

    return render(request, "tienda/detalle.html", {"juego": juego, "form": form})


def catalogo(request):
    juegos = Juego.objects.filter(disponible=True).select_related("categoria")

    q = request.GET.get("q", "").strip()
    categoria_id = request.GET.get("categoria", "")

    if q:
        juegos = juegos.filter(nombre__icontains=q)

    if categoria_id.isdigit():
        categoria_id = int(categoria_id)
        juegos = juegos.filter(categoria_id=categoria_id)
    else:
        categoria_id = None

    contexto = {
        "juegos": juegos,
        "categorias": Categoria.objects.all(),
        "q": q,
        "categoria_id": categoria_id,
    }
    return render(request, "tienda/catalogo.html", contexto)


@login_required
def comprobante(request, codigo):
    pedido = get_object_or_404(Pedido, codigo=codigo, usuario=request.user)
    return render(request, "tienda/comprobante.html", {"pedido": pedido})


@login_required
def mis_pedidos(request):
    pedidos = (
        Pedido.objects.filter(usuario=request.user)
        .select_related("juego")
        .order_by("-fecha")
    )
    return render(request, "tienda/mis_pedidos.html", {"pedidos": pedidos})


def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistroForm()
    return render(request, "tienda/registro.html", {"form": form})