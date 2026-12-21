from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.db import transaction

from EmpoApp.models import PerfilUsuario


@transaction.atomic
def bloquear_usuario(*, operador, usuario_id):
    permiso = (f"{PerfilUsuario._meta.app_label}.change_perfilusuario")
    if not (
        operador.is_authenticated
        and operador.is_active
        and operador.has_perm(permiso)
    ):
        raise PermissionDenied("Acceso no permitido.")

    usuario = get_user_model()
    

    usuario = usuario.objects.select_for_update().get(pk=usuario_id)
    if usuario.pk == operador.pk or usuario.is_superuser:
        raise PermissionDenied("No puedes bloquear esta cuenta.")
    perfil = PerfilUsuario.objects.select_for_update().get(
        usuario=usuario
    )

    usuario.is_active = False
    usuario.save(update_fields=["is_active"])

    perfil.estado = PerfilUsuario.Estado.BLOQUEADO
    perfil.save(update_fields=["estado"])