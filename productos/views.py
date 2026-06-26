import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from django.core.paginator import Paginator
from .models import Producto
from .forms import ProductoForm
from categorias.models import Categoria
from movimientos.models import Movimiento
from usuarios.models import Auditoria
from usuarios.utils import user_can_edit, user_is_admin


@login_required
def lista(request):
    productos = Producto.objects.all()
    query = request.GET.get('q', '')
    categoria_id = request.GET.get('categoria', '')
    marca = request.GET.get('marca', '')
    estado = request.GET.get('estado', '')
    stock = request.GET.get('stock', '')

    if query:
        productos = productos.filter(
            models.Q(nombre__icontains=query) |
            models.Q(marca__icontains=query) |
            models.Q(codigo_producto__icontains=query) |
            models.Q(numero_lote__icontains=query)
        )
    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    if marca:
        productos = productos.filter(marca__icontains=marca)
    if estado == 'activos':
        productos = productos.filter(estado=True)
    elif estado == 'inactivos':
        productos = productos.filter(estado=False)
    if stock == 'disponibles':
        productos = productos.filter(stock_actual__gt=0)
    elif stock == 'agotados':
        productos = productos.filter(stock_actual=0)
    elif stock == 'stock_bajo':
        productos = productos.filter(stock_actual__lte=models.F('stock_minimo'), stock_actual__gt=0)

    categorias_list = Categoria.objects.filter(estado=True)
    marcas_list = Producto.objects.values_list('marca', flat=True).distinct().order_by('marca')

    paginator = Paginator(productos, 15)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)

    context = {
        'productos': page_obj,
        'page_obj': page_obj,
        'categorias': categorias_list,
        'marcas': marcas_list,
        'query': query,
        'selected_categoria': categoria_id,
        'selected_marca': marca,
        'selected_estado': estado,
        'selected_stock': stock,
    }
    return render(request, 'productos/lista.html', context)


@login_required
def detalle(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    movimientos = Movimiento.objects.filter(producto=producto)[:10]
    return render(request, 'productos/detalle.html', {
        'producto': producto,
        'movimientos': movimientos,
    })


@login_required
def crear(request):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('productos:lista')
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()
            if 'imagen' in request.FILES:
                producto.imagen = request.FILES['imagen']
                producto.save()
            from inventario.models import Inventario
            Inventario.objects.create(
                producto=producto,
                stock_actual=producto.stock_actual,
                stock_minimo=producto.stock_minimo,
            )
            Auditoria.objects.create(
                usuario=request.user,
                accion='Producto creado',
                modelo_afectado='Producto',
                objeto_id=producto.id,
                detalle=f"Se creo el producto {producto.nombre}",
                direccion_ip=request.META.get('REMOTE_ADDR'),
            )
            messages.success(request, 'Producto creado correctamente.')
            return redirect('productos:lista')
        messages.error(request, 'Corrige los errores en el formulario.')
    else:
        form = ProductoForm()
    return render(request, 'productos/form.html', {'form': form, 'accion': 'Crear'})


@login_required
def editar(request, pk):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('productos:lista')
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            producto = form.save()
            if 'imagen' in request.FILES:
                if producto.imagen:
                    old_path = producto.imagen.path
                    if os.path.exists(old_path):
                        os.remove(old_path)
                producto.imagen = request.FILES['imagen']
                producto.save()
            if hasattr(producto, 'inventario'):
                inv = producto.inventario
                inv.stock_actual = producto.stock_actual
                inv.stock_minimo = producto.stock_minimo
                inv.save()
            Auditoria.objects.create(
                usuario=request.user,
                accion='Producto editado',
                modelo_afectado='Producto',
                objeto_id=producto.id,
                detalle=f"Se edito el producto {producto.nombre}",
                direccion_ip=request.META.get('REMOTE_ADDR'),
            )
            messages.success(request, 'Producto actualizado correctamente.')
            return redirect('productos:lista')
        messages.error(request, 'Corrige los errores en el formulario.')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'productos/form.html', {'form': form, 'accion': 'Editar'})


@login_required
def eliminar(request, pk):
    if not user_is_admin(request.user):
        messages.error(request, 'No tienes permisos para eliminar.')
        return redirect('productos:lista')
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.estado = False
        producto.save()
        Auditoria.objects.create(
            usuario=request.user,
            accion='Producto eliminado (logico)',
            modelo_afectado='Producto',
            objeto_id=producto.id,
            detalle=f"Se desactivo el producto {producto.nombre}",
            direccion_ip=request.META.get('REMOTE_ADDR'),
        )
        messages.success(request, 'Producto desactivado correctamente.')
        return redirect('productos:lista')
    return render(request, 'productos/eliminar.html', {'producto': producto})


@login_required
def toggle_estado(request, pk):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('productos:lista')
    producto = get_object_or_404(Producto, pk=pk)
    producto.estado = not producto.estado
    producto.save()
    estado_text = 'activado' if producto.estado else 'desactivado'
    messages.success(request, f'Producto {estado_text} correctamente.')
    return redirect('productos:lista')


@login_required
def eliminar_imagen(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if producto.imagen:
        if os.path.exists(producto.imagen.path):
            os.remove(producto.imagen.path)
        producto.imagen = None
        producto.save()
        messages.success(request, 'Imagen eliminada correctamente.')
    return redirect('productos:editar', pk=pk)
