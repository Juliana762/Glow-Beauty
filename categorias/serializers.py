from rest_framework import serializers
from .models import Categoria


class CategoriaSerializer(serializers.ModelSerializer):
    productos_count = serializers.SerializerMethodField()

    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion', 'estado', 'fecha_creacion', 'fecha_actualizacion', 'productos_count']

    def get_productos_count(self, obj):
        return obj.productos.filter(estado=True).count()
