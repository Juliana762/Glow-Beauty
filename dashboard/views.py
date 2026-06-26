from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, F, Q, Count
from productos.models import Producto
from movimientos.models import Movimiento, Alerta
from categorias.models import Categoria
import datetime


@login_required
def home(request):
    total_productos = Producto.objects.count()
    productos_activos = Producto.objects.filter(estado=True).count()
    productos_agotados = Producto.objects.filter(estado=True, stock_actual=0).count()
    productos_stock_bajo = Producto.objects.filter(
        estado=True, stock_actual__gt=0,
        stock_actual__lte=F('stock_minimo')
    ).count()

    hoy = datetime.date.today()
    fecha_limite = hoy + datetime.timedelta(days=30)
    proximos_vencer = Producto.objects.filter(
        estado=True, fecha_vencimiento__isnull=False,
        fecha_vencimiento__gte=hoy, fecha_vencimiento__lte=fecha_limite
    ).count()
    vencidos = Producto.objects.filter(
        estado=True, fecha_vencimiento__isnull=False,
        fecha_vencimiento__lt=hoy
    ).count()

    valor_inventario = Producto.objects.filter(estado=True).aggregate(
        total=Sum(F('precio_compra') * F('stock_actual'))
    )['total'] or 0

    ultimos_movimientos = Movimiento.objects.select_related('producto', 'usuario')[:10]
    alertas_recientes = Alerta.objects.filter(leida=False)[:5]
    total_alertas = Alerta.objects.filter(leida=False).count()

    productos_mas_stock = Producto.objects.filter(estado=True).order_by('-stock_actual')[:5]
    productos_menos_stock = Producto.objects.filter(estado=True, stock_actual__gt=0).order_by('stock_actual')[:5]
    productos_recientes = Producto.objects.filter(estado=True).order_by('-fecha_creacion')[:5]

    categorias_count = Categoria.objects.filter(estado=True).annotate(
        total_productos=Count('productos', filter=Q(productos__estado=True))
    ).order_by('-total_productos')[:5]

    marcas_count = Producto.objects.filter(estado=True).values('marca').annotate(
        total=Count('id')
    ).order_by('-total')[:5]

    context = {
        'total_productos': total_productos,
        'productos_activos': productos_activos,
        'productos_agotados': productos_agotados,
        'productos_stock_bajo': productos_stock_bajo,
        'proximos_vencer': proximos_vencer,
        'vencidos': vencidos,
        'valor_inventario': valor_inventario,
        'ultimos_movimientos': ultimos_movimientos,
        'alertas_recientes': alertas_recientes,
        'total_alertas': total_alertas,
        'productos_mas_stock': productos_mas_stock,
        'productos_menos_stock': productos_menos_stock,
        'productos_recientes': productos_recientes,
        'categorias_count': categorias_count,
        'marcas_count': marcas_count,
    }
    return render(request, 'dashboard/home.html', context)


@login_required
def alertas_list(request):
    alertas = Alerta.objects.select_related('producto').all()
    if request.method == 'POST':
        alerta_id = request.POST.get('alerta_id')
        if alerta_id:
            Alerta.objects.filter(id=alerta_id).update(leida=True)
            messages.success(request, 'Alerta marcada como leida.')
        return redirect('dashboard:alertas')
    return render(request, 'dashboard/alertas.html', {'alertas': alertas})


@login_required
def marcar_leida(request, pk):
    Alerta.objects.filter(id=pk).update(leida=True)
    messages.success(request, 'Alerta marcada como leida.')
    return redirect('dashboard:alertas')
