from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.shortcuts import get_object_or_404

from EmpoApp.models import Producto, Solicitud
from security.exigir_vendedor_activo import exigir_vendedor_activo


@transaction.atomic
def responder_solicitud(*, vendedor, solicitud_id, aceptar):
    exigir_vendedor_activo(vendedor)

    permiso = (
        f"{Solicitud._meta.app_label}.change_solicitud"
    )

    if not vendedor.has_perm(permiso):
        raise PermissionDenied("Acceso no permitido.")

    solicitud = get_object_or_404(
        Solicitud.objects.select_for_update(),
        pk=solicitud_id,
    )

    producto = Producto.objects.select_for_update().get(
        pk=solicitud.producto_id,
    )

    if producto.vendedor_id != vendedor.pk:
        raise PermissionDenied("Acceso no permitido.")

    if solicitud.estado != Solicitud.Estado.PENDIENTE:
        raise ValidationError(
            "La solicitud ya no está pendiente."
        )

    if aceptar:
        if (
            producto.estado != Producto.Estado.ACTIVO
            or producto.stock < solicitud.cantidad
        ):
            raise ValidationError(
                "El producto no tiene disponibilidad suficiente."
            )

        solicitud.estado = Solicitud.Estado.ACEPTADA
    else:
        solicitud.estado = Solicitud.Estado.RECHAZADA

    solicitud.full_clean()
    solicitud.save(update_fields=["estado"])

    return solicitud

