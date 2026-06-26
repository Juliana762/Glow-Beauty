from django.urls import path, include
from rest_framework.routers import DefaultRouter
from categorias.views_api import CategoriaViewSet
from productos.views_api import ProductoViewSet
from inventario.views_api import InventarioViewSet
from movimientos.views_api import MovimientoViewSet, AlertaViewSet

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'inventario', InventarioViewSet)
router.register(r'movimientos', MovimientoViewSet)
router.register(r'alertas', AlertaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
