from django.core.exceptions import PermissionDenied

from EmpoApp.models import PerfilUsuario

def exigir_usuario_activo(usuario):
    TEXT = "Acceso no permitido."
    if not usuario.is_authenticated or not usuario.is_active:
        raise PermissionDenied(TEXT)

    try:
        perfil = usuario.perfil
        
    except PerfilUsuario.DoesNotExist:
        raise PermissionDenied(TEXT)

    if perfil.estado != PerfilUsuario.Estado.ACTIVO:
        raise PermissionDenied(TEXT)

    return perfil