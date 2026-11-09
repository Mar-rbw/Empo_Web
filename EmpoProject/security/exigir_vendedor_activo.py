from django.core.exceptions import PermissionDenied

from .exigir_usuario_activo import exigir_usuario_activo
from EmpoApp.models import PerfilUsuario


def exigir_vendedor_activo(usuario):
    perfil = exigir_usuario_activo(usuario)

    if perfil.rol != PerfilUsuario.Rol.VENDEDOR:
        raise PermissionDenied("Se requiere un vendedor activo.")

    return perfil