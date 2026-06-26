from django import template
from django.contrib.auth.models import User

register = template.Library()


@register.filter
def user_role(user):
    try:
        return user.profile.rol
    except Exception:
        return 'Sin rol'


@register.filter
def user_can_edit(user):
    try:
        return user.profile.rol != 'Consulta'
    except Exception:
        return False


@register.filter
def user_is_admin(user):
    try:
        return user.profile.rol == 'Administrador'
    except Exception:
        return False
