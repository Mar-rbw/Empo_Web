from django.core.exceptions import ValidationError
from django.db import transaction

from EmpoApp.models import Producto


@transaction.atomic
def descontar_stock(*, producto_id, cantidad):
    if (
        isinstance(cantidad, bool)
        or not isinstance(cantidad, int)
        or cantidad <= 0
    ):
        raise ValidationError("Cantidad inválida.")

    producto = Producto.objects.select_for_update().get(
        pk=producto_id
    )

    if producto.estado != Producto.Estado.ACTIVO:
        raise ValidationError("Producto no disponible.")

    if cantidad > producto.stock:
        raise ValidationError("Stock insuficiente.")

    producto.stock -= cantidad

    if producto.stock == 0:
        producto.estado = Producto.Estado.AGOTADO

    producto.save(update_fields=["stock", "estado"])