from django import forms
from .models import Movimiento
from productos.models import Producto


class MovimientoForm(forms.ModelForm):
    class Meta:
        model = Movimiento
        fields = ['producto', 'tipo_movimiento', 'cantidad', 'observaciones']
        widgets = {
            'producto': forms.Select(attrs={'class': 'form-select'}),
            'tipo_movimiento': forms.Select(attrs={'class': 'form-select'}),
            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control', 'min': '1', 'placeholder': 'Cantidad',
            }),
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control', 'placeholder': 'Observaciones (opcional)', 'rows': 2,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['producto'].queryset = Producto.objects.filter(estado=True)
        self.fields['producto'].empty_label = 'Seleccione un producto'
