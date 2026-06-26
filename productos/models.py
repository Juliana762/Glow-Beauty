import re
from django.db import models
from django.core.exceptions import ValidationError
from categorias.models import Categoria


def validar_codigo_producto(valor):
    if not re.match(r'^[A-Z0-9\-]{3,30}$', valor):
        raise ValidationError('El codigo debe tener 3-30 caracteres y solo mayusculas, numeros y guiones.')


def validar_nombre(valor):
    if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ0-9\s]{3,100}$', valor):
        raise ValidationError('El nombre debe tener 3-100 caracteres.')


def validar_marca(valor):
    if not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ0-9\s]{2,50}$', valor):
        raise ValidationError('La marca debe tener 2-50 caracteres.')


class Producto(models.Model):
    codigo_producto = models.CharField(max_length=30, unique=True, validators=[validar_codigo_producto])
    nombre = models.CharField(max_length=100, validators=[validar_nombre])
    marca = models.CharField(max_length=50, validators=[validar_marca])
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, related_name='productos')
    descripcion = models.TextField(blank=True, null=True)
    precio_compra = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stock_actual = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=5)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    fecha_vencimiento = models.DateField(blank=True, null=True)
    numero_lote = models.CharField(max_length=50, blank=True, null=True)
    proveedor = models.CharField(max_length=100, blank=True, null=True)
    estado = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['nombre']

    def __str__(self):
        return f"{self.codigo_producto} - {self.nombre}"

    def clean(self):
        if self.precio_compra < 0:
            raise ValidationError({'precio_compra': 'El precio de compra no puede ser negativo.'})
        if self.precio_venta < 0:
            raise ValidationError({'precio_venta': 'El precio de venta no puede ser negativo.'})
        if self.stock_actual < 0:
            raise ValidationError({'stock_actual': 'El stock no puede ser negativo.'})
        if self.stock_minimo < 0:
            raise ValidationError({'stock_minimo': 'El stock minimo no puede ser negativo.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
