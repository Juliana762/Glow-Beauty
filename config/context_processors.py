from movimientos.models import Alerta


def alertas_globales(request):
    if request.user.is_authenticated:
        total_alertas = Alerta.objects.filter(leida=False).count()
        return {'total_alertas': total_alertas}
    return {}
