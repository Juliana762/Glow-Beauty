from django import forms
from .models import Inventario
from productos.models import Producto


class InventarioForm(forms.ModelForm):
    class Meta:
        model = Inventario
        fields = ['producto', 'stock_actual', 'stock_minimo', 'stock_maximo', 'ubicacion']
        widgets = {
            'producto': forms.Select(attrs={'class': 'form-select'}),
            'stock_actual': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '0',
            }),
            'stock_minimo': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '0',
            }),
            'stock_maximo': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '0',
            }),
            'ubicacion': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: Estante A - Nivel 3',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['producto'].queryset = Producto.objects.filter(estado=True)
        self.fields['producto'].empty_label = 'Seleccione un producto'
