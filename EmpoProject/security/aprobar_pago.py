from django.core.exceptions import ValidationError
from django.db import transaction

from EmpoApp.models import DetalleOrden, OrdenCompra, Pago
from security.descontar_stock import descontar_stock


@transaction.atomic
def aprobar_pago(*, pago_id):
    pago = Pago.objects.select_for_update().get(pk=pago_id)
    orden = OrdenCompra.objects.select_for_update().get(pk=pago.orden_id)

    if (
        pago.estado not in {Pago.Estado.PENDIENTE, Pago.Estado.PROCESANDO}
        or orden.estado != OrdenCompra.Estado.PENDIENTE_PAGO
    ):
        raise ValidationError("Este pago no se puede aprobar.")

    for d in orden.detalles.order_by("producto_id"):
        descontar_stock(producto_id=d.producto_id, cantidad=d.cantidad)

    orden.detalles.update(estado=DetalleOrden.Estado.CONFIRMADO)
    pago.estado = Pago.Estado.APROBADO
    pago.save(update_fields=["estado"])
    orden.estado = OrdenCompra.Estado.PAGADA
    orden.save(update_fields=["estado"])