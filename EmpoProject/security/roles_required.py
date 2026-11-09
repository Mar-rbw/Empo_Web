from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from EmpoApp.models import PerfilUsuario


def roles_required(*roles_permitidos):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_active:
                raise PermissionDenied("Cuenta inactiva.")

            try:
                perfil = request.user.perfil
            except PerfilUsuario.DoesNotExist as exc:
                raise PermissionDenied(
                    "El usuario no tiene un perfil."
                ) from exc

            if perfil.estado != PerfilUsuario.Estado.ACTIVO:
                raise PermissionDenied(
                    "Perfil inactivo o bloqueado."
                )

            if perfil.rol not in roles_permitidos:
                raise PermissionDenied(
                    "No tienes permiso para acceder."
                )

            return view_func(request, *args, **kwargs)

        return login_required(wrapper)

    return decorator