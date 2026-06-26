from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from datetime import date, timedelta
from categorias.models import Categoria
from productos.models import Producto
from inventario.models import Inventario
from movimientos.models import Movimiento, Alerta
from usuarios.models import Auditoria
import random


class Command(BaseCommand):
    help = 'Carga datos iniciales y de demostracion del sistema Glow Beauty'

    def handle(self, *args, **options):
        categorias_data = [
            {'nombre': 'Bases', 'descripcion': 'Bases de maquillaje para rostro'},
            {'nombre': 'Labiales', 'descripcion': 'Labiales, gloss y delineadores de labios'},
            {'nombre': 'Sombras', 'descripcion': 'Sombras de ojos y paletas'},
            {'nombre': 'Delineadores', 'descripcion': 'Delineadores de ojos liquidos y en lapiz'},
            {'nombre': 'Correctores', 'descripcion': 'Correctores de ojeras e imperfecciones'},
            {'nombre': 'Rubores', 'descripcion': 'Rubores en polvo, crema y liquido'},
            {'nombre': 'Iluminadores', 'descripcion': 'Iluminadores para rostro y cuerpo'},
            {'nombre': 'Polvos Compactos', 'descripcion': 'Polvos translucidos y compactos'},
            {'nombre': 'Brochas', 'descripcion': 'Brochas y pinceles para maquillaje'},
            {'nombre': 'Kits de Maquillaje', 'descripcion': 'Sets y kits completos de maquillaje'},
            {'nombre': 'Perfumes', 'descripcion': 'Perfumes y fragancias'},
            {'nombre': 'Cuidado Facial', 'descripcion': 'Productos para el cuidado del rostro'},
        ]

        created_cats = {}
        for cat in categorias_data:
            obj, _ = Categoria.objects.get_or_create(
                nombre=cat['nombre'],
                defaults={'descripcion': cat['descripcion']}
            )
            created_cats[cat['nombre']] = obj
        self.stdout.write(f'Categorias: {Categoria.objects.count()}')

        productos_data = [
            ('BASE-001', 'Base Liquida Matte', 'Maybelline', 'Bases', 18.50, 45.00, 25, 10, date.today() + timedelta(days=365), 'LOT-001', 'Distribuidora ABC'),
            ('BASE-002', 'Base en Crema HD', 'MAC', 'Bases', 35.00, 89.00, 8, 5, date.today() + timedelta(days=240), 'LOT-002', 'Cosmetic Import'),
            ('BASE-003', 'Base en Polvo Compacto', 'Loreal', 'Bases', 22.00, 55.00, 0, 5, date.today() + timedelta(days=180), 'LOT-003', 'Distribuidora ABC'),
            ('LAB-001', 'Labial Mate Rojo', 'MAC', 'Labiales', 25.00, 65.00, 40, 10, date.today() + timedelta(days=548), 'LOT-004', 'Cosmetic Import'),
            ('LAB-002', 'Gloss Brillante', 'NYX', 'Labiales', 12.00, 32.00, 15, 8, date.today() + timedelta(days=400), 'LOT-005', 'NYX Peru'),
            ('LAB-003', 'Labial Liquido', 'Revlon', 'Labiales', 15.00, 38.00, 3, 5, date.today() + timedelta(days=90), 'LOT-006', 'Revlon S.A.'),
            ('LAB-004', 'Delineador de Labios', 'Maybelline', 'Labiales', 8.00, 22.00, 0, 5, date.today() + timedelta(days=200), 'LOT-007', 'Distribuidora ABC'),
            ('SOM-001', 'Paleta de Sombras Nude', 'Urban Decay', 'Sombras', 55.00, 140.00, 12, 5, date.today() + timedelta(days=730), 'LOT-008', 'Urban Decay Corp'),
            ('SOM-002', 'Sombra Individual Glitter', 'NYX', 'Sombras', 10.00, 28.00, 50, 15, date.today() + timedelta(days=365), 'LOT-009', 'NYX Peru'),
            ('SOM-003', 'Paleta de Sombras Color', 'Loreal', 'Sombras', 35.00, 85.00, 6, 5, date.today() + timedelta(days=28), 'LOT-010', 'Loreal Peru'),
            ('DEL-001', 'Delineador Liquido Negro', 'Maybelline', 'Delineadores', 10.00, 28.00, 30, 10, date.today() + timedelta(days=300), 'LOT-011', 'Distribuidora ABC'),
            ('DEL-002', 'Delineador en Lapiz', 'Revlon', 'Delineadores', 8.00, 22.00, 20, 8, date.today() + timedelta(days=250), 'LOT-012', 'Revlon S.A.'),
            ('DEL-003', 'Delineador Gel', 'MAC', 'Delineadores', 18.00, 48.00, 0, 5, date.today() + timedelta(days=180), 'LOT-013', 'Cosmetic Import'),
            ('COR-001', 'Corrector Liquido', 'MAC', 'Correctores', 20.00, 55.00, 18, 6, date.today() + timedelta(days=365), 'LOT-014', 'Cosmetic Import'),
            ('COR-002', 'Corrector en Barra', 'Maybelline', 'Correctores', 12.00, 32.00, 5, 5, date.today() + timedelta(days=15), 'LOT-015', 'Distribuidora ABC'),
            ('RUB-001', 'Rubor en Polvo', 'Benefit', 'Rubores', 28.00, 72.00, 14, 5, date.today() + timedelta(days=500), 'LOT-016', 'Benefit Peru'),
            ('RUB-002', 'Rubor Liquido', 'NYX', 'Rubores', 15.00, 38.00, 2, 5, date.today() - timedelta(days=10), 'LOT-017', 'NYX Peru'),
            ('ILU-001', 'Iluminador en Polvo', 'MAC', 'Iluminadores', 32.00, 82.00, 10, 5, date.today() + timedelta(days=420), 'LOT-018', 'Cosmetic Import'),
            ('ILU-002', 'Iluminador Liquido', 'Benefit', 'Iluminadores', 30.00, 78.00, 0, 5, date.today() + timedelta(days=200), 'LOT-019', 'Benefit Peru'),
            ('POL-001', 'Polvo Compacto Translucido', 'Loreal', 'Polvos Compactos', 20.00, 52.00, 22, 8, date.today() + timedelta(days=300), 'LOT-020', 'Loreal Peru'),
            ('POL-002', 'Polvo Suelto', 'MAC', 'Polvos Compactos', 35.00, 88.00, 7, 5, date.today() + timedelta(days=365), 'LOT-021', 'Cosmetic Import'),
            ('BRO-001', 'Set de Brochas Profesional', 'Real Techniques', 'Brochas', 45.00, 120.00, 4, 3, None, 'LOT-022', 'Real Techniques'),
            ('BRO-002', 'Brocha para Base', 'Real Techniques', 'Brochas', 15.00, 38.00, 25, 10, None, 'LOT-023', 'Real Techniques'),
            ('KIT-001', 'Kit de Maquillaje Completo', 'NYX', 'Kits de Maquillaje', 80.00, 220.00, 3, 3, date.today() + timedelta(days=600), 'LOT-024', 'NYX Peru'),
            ('KIT-002', 'Kit de Labios', 'Revlon', 'Kits de Maquillaje', 30.00, 75.00, 6, 5, date.today() + timedelta(days=180), 'LOT-025', 'Revlon S.A.'),
            ('PER-001', 'Perfume Floral', 'Carolina Herrera', 'Perfumes', 120.00, 320.00, 5, 3, date.today() + timedelta(days=1095), 'LOT-026', 'Perfumes Import'),
            ('PER-002', 'Perfume Citrico', 'Natura', 'Perfumes', 55.00, 145.00, 12, 5, date.today() + timedelta(days=730), 'LOT-027', 'Natura Peru'),
            ('CUI-001', 'Crema Hidratante', 'Natura', 'Cuidado Facial', 25.00, 65.00, 20, 8, date.today() + timedelta(days=365), 'LOT-028', 'Natura Peru'),
            ('CUI-002', 'Serum Vitamina C', 'Loreal', 'Cuidado Facial', 40.00, 105.00, 1, 5, date.today() + timedelta(days=240), 'LOT-029', 'Loreal Peru'),
            ('CUI-003', 'Protector Solar Facial', 'Natura', 'Cuidado Facial', 30.00, 78.00, 0, 5, date.today() + timedelta(days=180), 'LOT-030', 'Natura Peru'),
        ]

        admin_user = User.objects.filter(username='admin').first()
        if not admin_user:
            admin_user = User.objects.create_superuser(username='admin', password='admin123')

        for code, name, brand, cat_name, buy, sell, stock, min_stock, expiry, lot, supplier in productos_data:
            cat = created_cats.get(cat_name)
            Producto.objects.get_or_create(
                codigo_producto=code,
                defaults={
                    'nombre': name,
                    'marca': brand,
                    'categoria': cat,
                    'precio_compra': buy,
                    'precio_venta': sell,
                    'stock_actual': stock,
                    'stock_minimo': min_stock,
                    'fecha_vencimiento': expiry,
                    'numero_lote': lot,
                    'proveedor': supplier,
                    'estado': True,
                }
            )
        self.stdout.write(f'Productos: {Producto.objects.count()}')

        for prod in Producto.objects.all():
            Inventario.objects.get_or_create(
                producto=prod,
                defaults={
                    'stock_actual': prod.stock_actual,
                    'stock_minimo': prod.stock_minimo,
                    'stock_maximo': max(prod.stock_actual * 5, 100),
                    'ubicacion': random.choice(['Estante A-1', 'Estante B-3', 'Estante C-2', 'Vitrina 1', 'Almacen Central', 'Zona Perfumeria']),
                }
            )
        self.stdout.write(f'Inventarios: {Inventario.objects.count()}')

        productos_con_stock = [p for p in Producto.objects.all() if p.stock_actual > 0]
        for prod in productos_con_stock[:10]:
            cantidad = random.randint(1, min(5, prod.stock_actual))
            stock_anterior = prod.stock_actual - cantidad
            Movimiento.objects.create(
                producto=prod,
                tipo_movimiento='Compra',
                cantidad=cantidad,
                stock_anterior=max(stock_anterior, 0),
                stock_nuevo=prod.stock_actual,
                usuario=admin_user,
                observaciones='Compra inicial de stock',
            )
        self.stdout.write(f'Movimientos: {Movimiento.objects.count()}')

        for prod in Producto.objects.all():
            if prod.fecha_vencimiento:
                dias = (prod.fecha_vencimiento - date.today()).days
                if dias < 0:
                    Alerta.objects.get_or_create(
                        producto=prod,
                        tipo_alerta='vencido',
                        defaults={'mensaje': f'{prod.nombre} vencio el {prod.fecha_vencimiento}', 'leida': False}
                    )
                elif dias <= 30:
                    Alerta.objects.get_or_create(
                        producto=prod,
                        tipo_alerta='proximo_vencer',
                        defaults={'mensaje': f'{prod.nombre} vence en {dias} dias ({prod.fecha_vencimiento})', 'leida': False}
                    )
            if prod.stock_actual == 0:
                Alerta.objects.get_or_create(
                    producto=prod,
                    tipo_alerta='agotado',
                    defaults={'mensaje': f'{prod.nombre} esta agotado', 'leida': False}
                )
            elif prod.stock_actual <= prod.stock_minimo:
                Alerta.objects.get_or_create(
                    producto=prod,
                    tipo_alerta='stock_bajo',
                    defaults={'mensaje': f'{prod.nombre} tiene solo {prod.stock_actual} unidades (minimo: {prod.stock_minimo})', 'leida': False}
                )

        self.stdout.write(f'Alertas: {Alerta.objects.count()}')

        for user_name in ['admin', 'bodega', 'consulta']:
            user = User.objects.filter(username=user_name).first()
            if user:
                Auditoria.objects.create(
                    usuario=user,
                    accion='Inicio de sesion',
                    modelo_afectado='Sistema',
                    detalle=f'Primer inicio de sesion de {user_name}',
                    direccion_ip='127.0.0.1',
                )

        self.stdout.write(self.style.SUCCESS(f'Datos cargados: {Categoria.objects.count()} categorias, '
                                              f'{Producto.objects.count()} productos, '
                                              f'{Inventario.objects.count()} inventarios, '
                                              f'{Movimiento.objects.count()} movimientos, '
                                              f'{Alerta.objects.count()} alertas'))
