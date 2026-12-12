from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Pedido


class PedidoForm(forms.ModelForm):
    cantidad = forms.IntegerField(min_value=1, max_value=5)

    class Meta:
        model = Pedido
        fields = ["nombre", "correo", "telefono", "cantidad"]

    def __init__(self, *args, juego=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.juego = juego

    def clean_cantidad(self):
        cantidad = self.cleaned_data["cantidad"]
        if self.juego and cantidad > self.juego.stock:
            raise forms.ValidationError(
                f"Solo hay {self.juego.stock} unidades disponibles."
            )
        return cantidad


class RegistroForm(UserCreationForm):
    first_name = forms.CharField(label="Nombre", max_length=150)
    email = forms.EmailField(label="Correo")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Ya existe una cuenta con este correo.")
        return email