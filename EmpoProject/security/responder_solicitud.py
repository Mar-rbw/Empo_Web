from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404

from EmpoApp.models import DetalleOrden, OrdenCompra, Producto, Solicitud
from security.exigir_vendedor_activo import exigir_vendedor_activo


def agregar_solicitud_a_orden(solicitud, producto):
    """Agrega una solicitud aceptada a la orden inicial abierta del comprador.

    Debe llamarse dentro de una transacción, con el usuario comprador ya bloqueado.
    Si no hay una orden inicial abierta, la crea.
    """
    orden = (
        OrdenCompra.objects.select_for_update()
        .filter(
            usuario_id=solicitud.comprador_id,
            orden_origen__isnull=True,
            estado=OrdenCompra.Estado.PENDIENTE,
        )
        .order_by("pk")
        .first()
    )

    if orden is None:
        orden = OrdenCompra(
            usuario_id=solicitud.comprador_id,
            estado=OrdenCompra.Estado.PENDIENTE,
            total=0,
        )
        orden.full_clean()
        orden.save()

    detalle = DetalleOrden(
        orden=orden,
        producto=producto,
        solicitud=solicitud,
        nombre_producto=producto.nombre,
        descripcion_producto=producto.descripcion,
        cantidad=solicitud.cantidad,
        precio_unitario=producto.precio,
        subtotal=solicitud.cantidad * producto.precio,
        estado=DetalleOrden.Estado.PENDIENTE,
    )
    detalle.full_clean()
    detalle.save()

    orden.total = orden.detalles.aggregate(t=Sum("subtotal"))["t"] or 0
    orden.save(update_fields=["total"])
    return orden


@transaction.atomic
def responder_solicitud(*, vendedor, solicitud_id, aceptar):
    exigir_vendedor_activo(vendedor)

    permiso = f"{Solicitud._meta.app_label}.change_solicitud"
    if not vendedor.has_perm(permiso):
        raise PermissionDenied("Acceso no permitido.")

    solicitud = get_object_or_404(
        Solicitud.objects.select_for_update(),
        pk=solicitud_id,
    )

    # Mismo orden de bloqueo que el carrito: primero el usuario, luego el producto.
    get_user_model().objects.select_for_update().get(pk=solicitud.comprador_id)

    producto = Producto.objects.select_for_update().get(pk=solicitud.producto_id)

    if producto.vendedor_id != vendedor.pk:
        raise PermissionDenied("Acceso no permitido.")

    if solicitud.estado != Solicitud.Estado.PENDIENTE:
        raise ValidationError("La solicitud ya no está pendiente.")

    if aceptar:
        if (
            producto.estado != Producto.Estado.ACTIVO
            or producto.stock < solicitud.cantidad
        ):
            raise ValidationError("El producto no tiene disponibilidad suficiente.")

        solicitud.estado = Solicitud.Estado.ACEPTADA
        solicitud.full_clean()
        solicitud.save(update_fields=["estado"])

        agregar_solicitud_a_orden(solicitud, producto)
    else:
        solicitud.estado = Solicitud.Estado.RECHAZADA
        solicitud.full_clean()
        solicitud.save(update_fields=["estado"])

    return solicitud