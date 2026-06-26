from django import forms
from .models import Producto
from categorias.models import Categoria


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = [
            'codigo_producto', 'nombre', 'marca', 'categoria', 'descripcion',
            'precio_compra', 'precio_venta', 'stock_actual', 'stock_minimo',
            'imagen', 'fecha_vencimiento', 'numero_lote', 'proveedor', 'estado',
        ]
        widgets = {
            'codigo_producto': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: BASE-001',
                'pattern': '[A-Z0-9\-]{3,30}', 'title': '3-30 caracteres: mayúsculas, números y guiones',
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Nombre del producto',
            }),
            'marca': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Marca del producto',
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-select',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control', 'placeholder': 'Descripción del producto', 'rows': 3,
            }),
            'precio_compra': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': '0.00', 'step': '0.01', 'min': '0',
            }),
            'precio_venta': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': '0.00', 'step': '0.01', 'min': '0',
            }),
            'stock_actual': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': '0', 'min': '0',
            }),
            'stock_minimo': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': '5', 'min': '0',
            }),
            'imagen': forms.FileInput(attrs={
                'class': 'form-control', 'accept': 'image/jpeg,image/png,image/webp',
            }),
            'fecha_vencimiento': forms.DateInput(attrs={
                'class': 'form-control', 'type': 'date',
            }),
            'numero_lote': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Número de lote',
            }),
            'proveedor': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Nombre del proveedor',
            }),
            'estado': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categoria'].queryset = Categoria.objects.filter(estado=True)
        self.fields['categoria'].empty_label = 'Seleccione una categoría'
