from rest_framework import viewsets, permissions, filters
from .models import Producto
from .serializers import ProductoSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'marca', 'codigo_producto', 'numero_lote', 'proveedor']
    ordering_fields = ['nombre', 'precio_venta', 'stock_actual', 'fecha_creacion']

    def get_queryset(self):
        queryset = Producto.objects.all()
        categoria = self.request.query_params.get('categoria', None)
        estado = self.request.query_params.get('estado', None)
        stock_bajo = self.request.query_params.get('stock_bajo', None)
        if categoria:
            queryset = queryset.filter(categoria_id=categoria)
        if estado is not None:
            queryset = queryset.filter(estado=estado.lower() == 'true')
        if stock_bajo is not None:
            from django.db.models import F
            queryset = queryset.filter(stock_actual__lte=F('stock_minimo'))
        return queryset
