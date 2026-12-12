from django.db import transaction
from rest_framework import serializers
from .models import Categoria, Juego, Pedido


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ["id", "nombre"]


class JuegoSerializer(serializers.ModelSerializer):
    categoria = serializers.StringRelatedField()
    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Juego
        fields = [
            "id",
            "nombre",
            "descripcion",
            "categoria",
            "imagen",
            "precio",
            "jugadores",
            "edad_minima",
            "stock",
            "agotado",
            "disponible",
        ]
        read_only_fields = [
            "id",
            "nombre",
            "descripcion",
            "categoria",
            "imagen",
            "jugadores",
            "edad_minima",
            "agotado",
        ]

    def get_agotado(self, obj):
        return obj.stock == 0


class PedidoSerializer(serializers.ModelSerializer):
    total = serializers.IntegerField(read_only=True)

    class Meta:
        model = Pedido
        fields = [
            "id",
            "codigo",
            "juego",
            "nombre",
            "correo",
            "telefono",
            "cantidad",
            "total",
            "fecha",
        ]
        read_only_fields = ["id", "codigo", "nombre", "correo", "total", "fecha"]
        extra_kwargs = {"cantidad": {"min_value": 1, "max_value": 5}}

    def validate(self, data):
        juego = data["juego"]
        cantidad = data["cantidad"]
        if not juego.disponible or juego.stock == 0:
            raise serializers.ValidationError(
                {"juego": "Este juego está agotado o no disponible."}
            )
        if cantidad > juego.stock:
            raise serializers.ValidationError(
                {"cantidad": f"Solo hay {juego.stock} unidades disponibles."}
            )
        return data

    def create(self, validated_data):
        usuario = self.context["request"].user
        with transaction.atomic():
            juego = Juego.objects.select_for_update().get(pk=validated_data["juego"].pk)
            cantidad = validated_data["cantidad"]
            if not juego.disponible or cantidad > juego.stock:
                raise serializers.ValidationError(
                    {"cantidad": "El stock cambió, intenta de nuevo."}
                )
            pedido = Pedido.objects.create(
                juego=juego,
                usuario=usuario,
                nombre=usuario.get_full_name() or usuario.username,
                correo=usuario.email,
                telefono=validated_data["telefono"],
                cantidad=cantidad,
            )
            juego.stock -= cantidad
            juego.save()
        return pedido