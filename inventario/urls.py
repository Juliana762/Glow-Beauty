from django.urls import path
from . import views

app_name = 'inventario'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('ajustar/<int:pk>/', views.ajustar, name='ajustar'),
]
