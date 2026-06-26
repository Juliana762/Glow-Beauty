from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, F
from django.core.paginator import Paginator
from .models import Inventario
from usuarios.utils import user_can_edit
from categorias.models import Categoria
from movimientos.models import Movimiento
from usuarios.models import Auditoria


@login_required
def lista(request):
    inventarios = Inventario.objects.select_related('producto__categoria').all()
    query = request.GET.get('q', '')
    categoria = request.GET.get('categoria', '')
    filtro = request.GET.get('filtro', '')

    if query:
        inventarios = inventarios.filter(
            Q(producto__nombre__icontains=query) |
            Q(producto__codigo_producto__icontains=query) |
            Q(producto__marca__icontains=query)
        )
    if categoria:
        inventarios = inventarios.filter(producto__categoria_id=categoria)
    if filtro == 'disponibles':
        inventarios = inventarios.filter(stock_actual__gt=0)
    elif filtro == 'agotados':
        inventarios = inventarios.filter(stock_actual=0)
    elif filtro == 'stock_bajo':
        inventarios = inventarios.filter(stock_actual__gt=0, stock_actual__lte=F('stock_minimo'))

    categorias_list = Categoria.objects.filter(estado=True)
    paginator = Paginator(inventarios, 15)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    return render(request, 'inventario/lista.html', {
        'inventarios': page_obj,
        'page_obj': page_obj,
        'categorias': categorias_list,
    })


@login_required
def ajustar(request, pk):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('inventario:lista')
    inventario = get_object_or_404(Inventario, pk=pk)
    if request.method == 'POST':
        nuevo_stock = request.POST.get('stock_actual')
        try:
            nuevo_stock = int(nuevo_stock)
            if nuevo_stock < 0:
                raise ValueError
            diferencia = nuevo_stock - inventario.stock_actual
            tipo = 'Ajuste positivo' if diferencia > 0 else 'Ajuste negativo'
            stock_anterior = inventario.stock_actual
            inventario.stock_actual = nuevo_stock
            inventario.save()
            producto = inventario.producto
            producto.stock_actual = nuevo_stock
            producto.save()
            Movimiento.objects.create(
                producto=producto,
                tipo_movimiento=tipo,
                cantidad=abs(diferencia),
                stock_anterior=stock_anterior,
                stock_nuevo=nuevo_stock,
                usuario=request.user,
                observaciones=request.POST.get('observaciones', ''),
            )
            Auditoria.objects.create(
                usuario=request.user,
                accion='Cambio de stock',
                modelo_afectado='Inventario',
                objeto_id=inventario.id,
                detalle=f"Stock de {producto.nombre}: {stock_anterior} -> {nuevo_stock}",
                direccion_ip=request.META.get('REMOTE_ADDR'),
            )
            messages.success(request, 'Stock actualizado correctamente.')
        except (ValueError, TypeError):
            messages.error(request, 'Ingrese un valor de stock valido.')
        return redirect('inventario:lista')
    return render(request, 'inventario/ajustar.html', {'inventario': inventario})
