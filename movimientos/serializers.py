from rest_framework import serializers
from .models import Movimiento, Alerta


class MovimientoSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)
    usuario_nombre = serializers.CharField(source='usuario.username', read_only=True)

    class Meta:
        model = Movimiento
        fields = [
            'id', 'producto', 'producto_nombre', 'tipo_movimiento',
            'cantidad', 'stock_anterior', 'stock_nuevo',
            'usuario', 'usuario_nombre', 'fecha', 'hora', 'observaciones',
        ]


class AlertaSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)

    class Meta:
        model = Alerta
        fields = ['id', 'producto', 'producto_nombre', 'tipo_alerta', 'mensaje', 'leida', 'fecha_creacion']
