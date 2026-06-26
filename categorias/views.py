from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Categoria
from .forms import CategoriaForm
from usuarios.utils import user_can_edit, user_is_admin


@login_required
def lista(request):
    categorias = Categoria.objects.all()
    paginator = Paginator(categorias, 15)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    return render(request, 'categorias/lista.html', {
        'categorias': page_obj,
        'page_obj': page_obj,
    })


@login_required
def crear(request):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('categorias:lista')
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria creada correctamente.')
            return redirect('categorias:lista')
        messages.error(request, 'Corrige los errores en el formulario.')
    else:
        form = CategoriaForm()
    return render(request, 'categorias/form.html', {'form': form, 'accion': 'Crear'})


@login_required
def editar(request, pk):
    if not user_can_edit(request.user):
        messages.error(request, 'No tienes permisos para realizar esta accion.')
        return redirect('categorias:lista')
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria actualizada correctamente.')
            return redirect('categorias:lista')
        messages.error(request, 'Corrige los errores en el formulario.')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'categorias/form.html', {'form': form, 'accion': 'Editar'})


@login_required
def eliminar(request, pk):
    if not user_is_admin(request.user):
        messages.error(request, 'No tienes permisos para eliminar.')
        return redirect('categorias:lista')
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Categoria eliminada correctamente.')
        return redirect('categorias:lista')
    return render(request, 'categorias/eliminar.html', {'categoria': categoria})
