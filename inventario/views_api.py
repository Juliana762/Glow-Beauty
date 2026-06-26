from rest_framework import viewsets, permissions
from .models import Inventario
from .serializers import InventarioSerializer


class InventarioViewSet(viewsets.ModelViewSet):
    queryset = Inventario.objects.select_related('producto__categoria').all()
    serializer_class = InventarioSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Inventario.objects.select_related('producto__categoria').all()
        stock_bajo = self.request.query_params.get('stock_bajo', None)
        agotados = self.request.query_params.get('agotados', None)
        if stock_bajo is not None:
            from django.db.models import F
            queryset = queryset.filter(stock_actual__lte=F('stock_minimo'), stock_actual__gt=0)
        if agotados is not None:
            queryset = queryset.filter(stock_actual=0)
        return queryset
