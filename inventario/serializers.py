from rest_framework import serializers
from .models import Inventario


class InventarioSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)
    producto_codigo = serializers.CharField(source='producto.codigo_producto', read_only=True)
    producto_categoria = serializers.CharField(source='producto.categoria.nombre', read_only=True)
    producto_precio = serializers.DecimalField(source='producto.precio_venta', max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Inventario
        fields = [
            'id', 'producto', 'producto_nombre', 'producto_codigo',
            'producto_categoria', 'producto_precio',
            'stock_actual', 'stock_minimo', 'stock_maximo',
            'ubicacion', 'ultima_actualizacion',
        ]
