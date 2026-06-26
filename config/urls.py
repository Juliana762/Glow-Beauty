from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponseRedirect
from django.urls import reverse


def root_redirect(request):
    if request.user.is_authenticated:
        return HttpResponseRedirect(reverse('dashboard:home'))
    return HttpResponseRedirect(reverse('usuarios:login'))


urlpatterns = [
    path('', root_redirect, name='root'),
    path('admin/', admin.site.urls),
    path('usuarios/', include('usuarios.urls')),
    path('categorias/', include('categorias.urls')),
    path('productos/', include('productos.urls')),
    path('inventario/', include('inventario.urls')),
    path('movimientos/', include('movimientos.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
