from rest_framework import serializers
from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = Producto
        fields = [
            'id', 'codigo_producto', 'nombre', 'marca', 'categoria', 'categoria_nombre',
            'descripcion', 'precio_compra', 'precio_venta', 'stock_actual', 'stock_minimo',
            'imagen', 'fecha_vencimiento', 'numero_lote', 'proveedor', 'estado',
            'fecha_creacion', 'fecha_actualizacion',
        ]
