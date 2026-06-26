def get_user_role(user):
    try:
        return user.profile.rol
    except Exception:
        return 'Consulta'


def user_is_admin(user):
    return get_user_role(user) == 'Administrador'


def user_can_edit(user):
    return get_user_role(user) != 'Consulta'
