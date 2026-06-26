from rest_framework import viewsets, permissions, mixins
from .models import Movimiento, Alerta
from .serializers import MovimientoSerializer, AlertaSerializer


class MovimientoViewSet(mixins.CreateModelMixin,
                        mixins.ListModelMixin,
                        mixins.RetrieveModelMixin,
                        viewsets.GenericViewSet):
    queryset = Movimiento.objects.select_related('producto', 'usuario').all()
    serializer_class = MovimientoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class AlertaViewSet(mixins.ListModelMixin,
                    mixins.RetrieveModelMixin,
                    viewsets.GenericViewSet):
    queryset = Alerta.objects.select_related('producto').all()
    serializer_class = AlertaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Alerta.objects.select_related('producto').all()
        leida = self.request.query_params.get('leida', None)
        if leida is not None:
            queryset = queryset.filter(leida=leida.lower() == 'true')
        return queryset
