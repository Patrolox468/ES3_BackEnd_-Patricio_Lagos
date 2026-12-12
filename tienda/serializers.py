from rest_framework import serializers
from .models import Categoria, Juego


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