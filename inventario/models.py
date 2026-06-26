from django.db import models
from productos.models import Producto


class Inventario(models.Model):
    producto = models.OneToOneField(Producto, on_delete=models.CASCADE, related_name='inventario')
    stock_actual = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=5)
    stock_maximo = models.IntegerField(default=100)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)
    ultima_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Inventario'
        verbose_name_plural = 'Inventarios'

    def __str__(self):
        return f"Inventario: {self.producto.nombre}"

    def stock_bajo(self):
        return self.stock_actual <= self.stock_minimo

    def agotado(self):
        return self.stock_actual <= 0
