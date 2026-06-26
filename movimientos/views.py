from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Movimiento, Alerta
from .forms import MovimientoForm
from usuarios.models import Auditoria
from usuarios.utils import user_can_edit
import datetime


@login_required
def lista(request):
    movimientos = Movimiento.objects.select_related('producto', 'usuario').all()
    query = request.GET.get('q', '')
    tipo = request.GET.get('tipo', '')

    if query:
        movimientos = movimientos.filter(
            Q(producto__nombre__icontains=query) |
            Q(producto__codigo_producto__icontains=query) |
            Q(usuario__username__icontains=query)
        )
    if tipo:
        movimientos = movimientos.filter(tipo_movimiento=tipo)

    paginator = Paginator(movimientos, 20)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    tipos_entrada = ['Compra', 'Ajuste positivo', 'Devolucion proveedor']
    tipos_salida = ['Venta', 'Producto danado', 'Producto vencido', 'Ajuste negativo']

    return render(request, 'movimientos/lista.html', {
        'movimientos': page_obj,
        'page_obj': page_obj,
        'tipos_entrada': tipos_entrada,
        'tipos_salida': tipos_salida,
    })


@login_required
def registrar(request):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('movimientos:lista')
    if request.method == 'POST':
        form = MovimientoForm(request.POST)
        if form.is_valid():
            movimiento = form.save(commit=False)
            movimiento.usuario = request.user
            producto = movimiento.producto
            movimiento.stock_anterior = producto.stock_actual

            es_entrada = movimiento.tipo_movimiento in ['Compra', 'Ajuste positivo', 'Devolucion proveedor']
            if es_entrada:
                movimiento.stock_nuevo = producto.stock_actual + movimiento.cantidad
            else:
                if movimiento.cantidad > producto.stock_actual:
                    messages.error(request, f'No hay suficiente stock. Disponible: {producto.stock_actual}')
                    return render(request, 'movimientos/form.html', {'form': form, 'accion': 'Registrar'})
                movimiento.stock_nuevo = producto.stock_actual - movimiento.cantidad

            producto.stock_actual = movimiento.stock_nuevo
            producto.save()

            if hasattr(producto, 'inventario'):
                inv = producto.inventario
                inv.stock_actual = movimiento.stock_nuevo
                inv.save()

            movimiento.save()

            tipo_alerta = 'entrada' if es_entrada else 'salida'
            Alerta.objects.create(
                producto=producto,
                tipo_alerta=tipo_alerta,
                mensaje=f"{'Entrada' if es_entrada else 'Salida'} registrada: {movimiento.cantidad} unidades de {producto.nombre}",
            )

            if producto.stock_actual <= producto.stock_minimo and producto.stock_actual > 0:
                Alerta.objects.create(
                    producto=producto,
                    tipo_alerta='stock_bajo',
                    mensaje=f"Stock bajo: {producto.nombre} tiene {producto.stock_actual} unidades (minimo: {producto.stock_minimo})",
                )
            elif producto.stock_actual == 0:
                Alerta.objects.create(
                    producto=producto,
                    tipo_alerta='agotado',
                    mensaje=f"Producto agotado: {producto.nombre}",
                )

            if producto.fecha_vencimiento:
                dias_restantes = (producto.fecha_vencimiento - datetime.date.today()).days
                if 0 <= dias_restantes <= 30:
                    Alerta.objects.create(
                        producto=producto,
                        tipo_alerta='proximo_vencer',
                        mensaje=f"Proximo a vencer: {producto.nombre} vence el {producto.fecha_vencimiento}",
                    )
                elif dias_restantes < 0:
                    Alerta.objects.create(
                        producto=producto,
                        tipo_alerta='vencido',
                        mensaje=f"Producto vencido: {producto.nombre} vencio el {producto.fecha_vencimiento}",
                    )

            Auditoria.objects.create(
                usuario=request.user,
                accion=f"{'Entrada' if es_entrada else 'Salida'} registrada",
                modelo_afectado='Movimiento',
                objeto_id=movimiento.id,
                detalle=f"{movimiento.tipo_movimiento}: {movimiento.cantidad} unidades de {producto.nombre}",
                direccion_ip=request.META.get('REMOTE_ADDR'),
            )

            messages.success(request, 'Movimiento registrado correctamente.')
            return redirect('movimientos:lista')
        messages.error(request, 'Corrige los errores en el formulario.')
    else:
        form = MovimientoForm()
    return render(request, 'movimientos/form.html', {'form': form, 'accion': 'Registrar'})
