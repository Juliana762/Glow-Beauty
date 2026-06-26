from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),
    path('alertas/', views.alertas_list, name='alertas'),
    path('alertas/marcar-leida/<int:pk>/', views.marcar_leida, name='marcar_leida'),
]
