from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('detalle/<int:pk>/', views.detalle, name='detalle'),
    path('crear/', views.crear, name='crear'),
    path('editar/<int:pk>/', views.editar, name='editar'),
    path('eliminar/<int:pk>/', views.eliminar, name='eliminar'),
    path('toggle-estado/<int:pk>/', views.toggle_estado, name='toggle_estado'),
    path('eliminar-imagen/<int:pk>/', views.eliminar_imagen, name='eliminar_imagen'),
]
