from django.db import models
from django.contrib.auth.models import User
from productos.models import Producto


class Movimiento(models.Model):
    TIPOS_ENTRADA = (
        ('Compra', 'Compra'),
        ('Ajuste positivo', 'Ajuste positivo'),
        ('Devolución proveedor', 'Devolución proveedor'),
    )
    TIPOS_SALIDA = (
        ('Venta', 'Venta'),
        ('Producto dañado', 'Producto dañado'),
        ('Producto vencido', 'Producto vencido'),
        ('Ajuste negativo', 'Ajuste negativo'),
    )
    TIPOS = TIPOS_ENTRADA + TIPOS_SALIDA

    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='movimientos')
    tipo_movimiento = models.CharField(max_length=30, choices=TIPOS)
    cantidad = models.IntegerField()
    stock_anterior = models.IntegerField()
    stock_nuevo = models.IntegerField()
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    fecha = models.DateField(auto_now_add=True)
    hora = models.TimeField(auto_now_add=True)
    observaciones = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = 'Movimiento'
        verbose_name_plural = 'Movimientos'
        ordering = ['-fecha', '-hora']

    def __str__(self):
        return f"{self.tipo_movimiento} - {self.producto.nombre} ({self.cantidad})"


class Alerta(models.Model):
    TIPOS = (
        ('stock_bajo', 'Stock Bajo'),
        ('agotado', 'Producto Agotado'),
        ('proximo_vencer', 'Próximo a Vencer'),
        ('vencido', 'Producto Vencido'),
        ('entrada', 'Entrada Registrada'),
        ('salida', 'Salida Registrada'),
    )

    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='alertas', null=True, blank=True)
    tipo_alerta = models.CharField(max_length=20, choices=TIPOS)
    mensaje = models.TextField()
    leida = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Alerta'
        verbose_name_plural = 'Alertas'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"[{self.tipo_alerta}] {self.mensaje[:50]}"
