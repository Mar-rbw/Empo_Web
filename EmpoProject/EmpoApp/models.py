from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from security.validate_rut import validate_rut, normalizar_rut
from security.validate_image_size import validate_image_size
from security.validate_image_content import validate_image_content
from security.constants import ALLOWED_IMAGE_EXTENSIONS
from django.db import models
from django.db.models import Q, F
from django.utils import timezone




# Nota: Agregar T.atomic https://www.geeksforgeeks.org/python/transaction-atomic-with-django/
# Nota: Terminar de implementar verbose_name, Verbose_name_plural


""" Lo que se heredo de AUTH_USER
    AUTH_USER {
        int id PK
        string username UK
        string password
        string first_name
        string last_name
        string email
        boolean is_staff
        boolean is_active
        boolean is_superuser
        datetime last_login
        datetime date_joined
    } """

class PerfilUsuario(models.Model):
    class Rol(models.TextChoices):
        COMPRADOR = "Comprador", "Comprador"
        VENDEDOR = "Vendedor", "Vendedor"

    class Estado(models.TextChoices):
        ACTIVO = "Activo", "Activo"
        INACTIVO = "Inactivo", "Inactivo"
        BLOQUEADO = "Bloqueado", "Bloqueado"

    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil", db_column="id_usuario")
    rut = models.CharField(max_length=12, unique=True, validators=[validate_rut])
    celular = models.CharField(max_length=20, blank=True)
    direccion = models.CharField(max_length=255, blank=True)
    telefono_fijo = models.CharField(max_length=20, blank=True)
    pais = models.CharField(max_length=100, blank=True)
    ciudad = models.CharField(max_length=100, blank=True)
    region = models.CharField(max_length=100, blank=True)
    codigo_postal = models.CharField(max_length=20, blank=True)
    rol = models.CharField(max_length=20, choices=Rol.choices, default=Rol.COMPRADOR)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.ACTIVO)
    rutaImagen = models.ImageField(
        upload_to="perfilUsuario/%Y/%m",
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=ALLOWED_IMAGE_EXTENSIONS,
            ),
            validate_image_size,
            validate_image_content,
        ]
    )

    class Meta:
        db_table = "perfil_usuario"
        verbose_name = "Perfil de usuario"
        verbose_name_plural = "Perfiles de usuarios"

    def __str__(self):
        return f"{self.usuario.username} ({self.rol})"

    def clean_fields(self, exclude=None):
        if self.rut and (exclude is None or "rut" not in exclude):
            self.rut = normalizar_rut(self.rut)

        super().clean_fields(exclude=exclude)

    def clean(self):
        super().clean()

        telefono = (self.telefono_fijo or "").strip()

        if self.rol == self.Rol.VENDEDOR and not telefono:
            raise ValidationError({
                "telefono_fijo": "Obligatorio para vendedores."
            })
        
class Categoria(models.Model):
    nombre = models.CharField(max_length=120)

    class Meta:
        db_table = "categoria"
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    class Estado(models.TextChoices):
        ACTIVO = "Activo", "Activo"
        AGOTADO = "Agotado", "Agotado"
        INACTIVO = "Inactivo", "Inactivo"

    vendedor = models.ForeignKey(User, on_delete=models.PROTECT, related_name="productos_publicados", db_column="id_vendedor")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name="productos", db_column="id_categoria")
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(max_length=500)
    precio = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)
    rutaImagen = models.ImageField(
        upload_to="producto/%Y/%m",
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=ALLOWED_IMAGE_EXTENSIONS,
            ),
            validate_image_size,
            validate_image_content,
        ]
    )
    fecha_publicacion = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.ACTIVO)
    

    class Meta:
        db_table = "producto"
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        constraints = [models.CheckConstraint(condition=Q(precio__gt=0), name="producto_precio_positivo")]

    def clean(self):
        super().clean()
        if self.stock == 0 and self.estado == self.Estado.ACTIVO:
            raise ValidationError({"estado": "Un producto sin stock no puede estar Activo."})
        if self.stock > 0 and self.estado == self.Estado.AGOTADO:
            raise ValidationError({"estado": "Con stock disponible no puede estar Agotado."})

    def save(self, *args, **kwargs):
        if self.stock == 0 and self.estado != self.Estado.INACTIVO:
            self.estado = self.Estado.AGOTADO
        elif self.stock > 0 and self.estado == self.Estado.AGOTADO:
            self.estado = self.Estado.ACTIVO
        campos = kwargs.get("update_fields")
        if campos is not None and "stock" in campos:
            kwargs["update_fields"] = set(campos) | {"estado"}
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = "etiqueta"
        verbose_name = "Etiqueta"
        verbose_name_plural = "Etiquetas"

    def __str__(self):
        return self.nombre


class EtiquetaProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="etiquetas_asignadas", db_column="id_producto")
    etiqueta = models.ForeignKey(Etiqueta, on_delete=models.CASCADE, related_name="productos_asignados", db_column="id_etiqueta")

    class Meta:
        db_table = "etiqueta_producto"
        verbose_name = "Etiqueta de Producto"
        verbose_name_plural = "Etiquetas de Productos"
        constraints = [models.UniqueConstraint(fields=["producto", "etiqueta"], name="uq_etiqueta_producto")]

    def clean(self):
        super().clean()
        if self.producto_id is not None:
            asignadas = EtiquetaProducto.objects.filter(producto_id=self.producto_id)
            if self.pk:
                asignadas = asignadas.exclude(pk=self.pk)
            if asignadas.count() >= 5:
                raise ValidationError("Un producto admite como máximo cinco etiquetas.")

    def __str__(self):
        return f"{self.producto_id} - {self.etiqueta_id}"


class Solicitud(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "Pendiente", "Pendiente"
        ACEPTADA = "Aceptada", "Aceptada"
        RECHAZADA = "Rechazada", "Rechazada"
        CANCELADA = "Cancelada", "Cancelada"

    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name="solicitudes", db_column="id_producto")
    comprador = models.ForeignKey(User, on_delete=models.PROTECT, related_name="solicitudes", db_column="id_comprador")
    cantidad = models.PositiveIntegerField()
    fecha = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.PENDIENTE)

    class Meta:
        db_table = "solicitud"
        verbose_name = "Solicitud"
        verbose_name_plural = "Solicitudes"
        constraints = [
            models.CheckConstraint(condition=Q(cantidad__gt=0), name="solicitud_cantidad_positiva"),
            models.UniqueConstraint(fields=["producto", "comprador"], condition=Q(estado="Pendiente"), name="uq_solicitud_pendiente_producto_comprador"),
        ]

    def clean(self):
        super().clean()
        if (not self.producto_id) or (not self.comprador_id):
            return
        if self.producto.vendedor_id == self.comprador_id:
            raise ValidationError("No puedes solicitar tus propios productos.")
        if self.estado == self.Estado.PENDIENTE:
            if (self.producto.stock == 0) or (self.producto.estado != Producto.Estado.ACTIVO):
                raise ValidationError("El producto no está disponible para solicitudes.")
            if self.cantidad > self.producto.stock:
                raise ValidationError({"cantidad": "La cantidad solicitada supera el stock disponible."})

    def __str__(self):
        return f"Solicitud {self.pk}"


class MetodoPago(models.Model):
    class Estado(models.TextChoices):
        ACTIVO = "Activo", "Activo"
        INACTIVO = "Inactivo", "Inactivo"

    tipo = models.CharField(max_length=100)
    proveedor = models.CharField(max_length=150)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.INACTIVO)

    class Meta:
        db_table = "metodo_pago"
        verbose_name = "Metodo de Pago"
        verbose_name_plural = "Metodos de Pago"

    def __str__(self):
        return f"{self.tipo} - {self.proveedor}"


class PasarelaPago(models.Model):
    class Estado(models.TextChoices):
        OPERATIVA = "Operativa", "Operativa"
        INACTIVA = "Inactiva", "Inactiva"
        MANTENIMIENTO = "Mantenimiento", "Mantenimiento"

    proveedor = models.CharField(max_length=150)
    direccion_facturacion = models.CharField(max_length=255)
    token_pago = models.CharField(max_length=255)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.OPERATIVA)

    class Meta:
        db_table = "pasarela_pago"
        verbose_name = "Pasarela de pago"
        verbose_name_plural = "Pasarelas de Pagos"

    def __str__(self):
        return self.proveedor


class CarritoCompra(models.Model):
    class Estado(models.TextChoices):
        ACTIVO = "Activo", "Activo"
        CONVERTIDO = "Convertido", "Convertido"
        ABANDONADO = "Abandonado", "Abandonado"

    comprador = models.ForeignKey(User, on_delete=models.PROTECT, related_name="carritos", db_column="id_comprador")
    fecha = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.ACTIVO)

    class Meta:
        db_table = "carrito_compra"
        verbose_name = "Carrito de compras"
        verbose_name_plural = "Carritos de Compras"

    def __str__(self):
        return f"Carrito {self.pk}"


class DetalleCarrito(models.Model):
    carrito = models.ForeignKey(CarritoCompra, on_delete=models.CASCADE, related_name="detalles", db_column="id_carrito")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name="detalles_carrito", db_column="id_producto")
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.PositiveIntegerField()

    class Meta:
        db_table = "detalle_carrito"
        verbose_name = "Detalle de carrito"
        verbose_name_plural = "Detalles de Carritos"
        constraints = [
            models.CheckConstraint(condition=Q(cantidad__gt=0), name="detalle_carrito_cantidad_positiva"),
            models.CheckConstraint(condition=Q(precio_unitario__gt=0), name="detalle_carrito_precio_positivo"),
            models.UniqueConstraint(fields=["carrito", "producto"], name="uq_carrito_producto")
        ]

    def clean(self):
        super().clean()
        if self.carrito_id and self.producto_id:
            if self.carrito.comprador_id == self.producto.vendedor_id:
                raise ValidationError("No puedes añadir tus propios productos al carrito.")
            if (self.producto.stock == 0) or (self.producto.estado != Producto.Estado.ACTIVO):
                raise ValidationError("El producto no está disponible.")
            if self.cantidad > self.producto.stock:
                raise ValidationError({"cantidad": "La cantidad supera el stock disponible."})

    def __str__(self):
        return f"Detalle carrito {self.pk}"


class OrdenCompra(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "Pendiente", "Pendiente"
        PENDIENTE_APROBACION = "Pendiente_Aprobacion", "Pendiente de Aprobacion"
        PENDIENTE_PAGO = "Pendiente_Pago", "Pendiente de pago"
        PROCESANDO = "Procesando", "Procesando"
        PAGADA = "Pagada", "Pagada"
        CANCELADA = "Cancelada", "Cancelada"
        REEMBOLSADA = "Reembolsada", "Reembolsada"

    usuario = models.ForeignKey(User, on_delete=models.PROTECT, related_name="ordenes", db_column="id_usuario")
    metodo_pago = models.ForeignKey(
        MetodoPago,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="ordenes",
        db_column="id_metodo_pago",
    )
    orden_origen = models.ForeignKey("self", on_delete=models.PROTECT, null=True, blank=True, related_name="ordenes_pago")
    pasarela = models.ForeignKey(
        PasarelaPago,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="ordenes",
        db_column="id_pasarela",
    )
    fecha = models.DateTimeField(default=timezone.now)
    estado = models.CharField(
        max_length=25,
        choices=Estado.choices,
        default=Estado.PENDIENTE_APROBACION,
    )
    total = models.PositiveIntegerField()

    class Meta:
        db_table = "orden_compra"
        verbose_name = "Orden de compra"
        verbose_name_plural = "Ordenes de Compras"


    
    def clean(self):
        super().clean()

        errores = {}

        if self.orden_origen_id is None:
            # Orden inicial.
            if self.estado in {
                self.Estado.PENDIENTE_PAGO,
                self.Estado.PROCESANDO,
                self.Estado.PAGADA,
                self.Estado.REEMBOLSADA,
            }:
                errores["estado"] = (
                    "La orden inicial no puede tener un estado de pago."
                )

        else:
            # Orden de pago.
            if self.estado in {
                self.Estado.PENDIENTE,
                self.Estado.PENDIENTE_APROBACION,
            }:
                errores["estado"] = (
                    "La orden de pago no puede estar pendiente de aprobación."
                )

            if self.pk and self.orden_origen_id == self.pk:
                errores["orden_origen"] = (
                    "Una orden no puede ser su propio origen."
                )
            else:
                origen = self.orden_origen

                if origen.orden_origen_id is not None:
                    errores["orden_origen"] = (
                        "El origen debe ser una orden inicial."
                    )

                elif origen.usuario_id != self.usuario_id:
                    errores["orden_origen"] = (
                        "La orden inicial pertenece a otro comprador."
                    )

            if not self.metodo_pago_id:
                errores["metodo_pago"] = (
                    "Selecciona un método de pago."
                )

            if not self.pasarela_id:
                errores["pasarela"] = (
                    "Selecciona una pasarela."
                )

        if errores:
            raise ValidationError(errores)
        
    def __str__(self):
        return f"Orden {self.pk}"

class DetalleOrden(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "Pendiente", "Pendiente"
        CONFIRMADO = "Confirmado", "Confirmado"
        PREPARANDO = "Preparando", "Preparando"
        ENVIADO = "Enviado", "Enviado"
        ENTREGADO = "Entregado", "Entregado"
        CANCELADO = "Cancelado", "Cancelado"
        REEMBOLSADO = "Reembolsado", "Reembolsado"

    orden = models.ForeignKey(OrdenCompra, on_delete=models.PROTECT, related_name="detalles", db_column="id_orden")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT, related_name="detalles_orden", db_column="id_producto")
    solicitud = models.ForeignKey(Solicitud, on_delete=models.PROTECT, related_name="detalles_orden", db_column="id_solicitud")
    detalle_origen = models.ForeignKey("self", on_delete=models.PROTECT, null=True, blank=True, related_name="detalles_pago")
    nombre_producto = models.CharField(max_length=200, null=True)
    descripcion_producto = models.TextField(max_length=500, null=True)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.PositiveIntegerField()
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.PENDIENTE)
    subtotal = models.PositiveIntegerField()

    class Meta:
        db_table = "detalle_orden"
        verbose_name = "Detalle de Orden"
        verbose_name_plural = "Detalles de Ordenes"
        constraints = [
            models.CheckConstraint(condition=Q(cantidad__gt=0), name="detalle_orden_cantidad_positiva"),
            models.CheckConstraint(condition=Q(precio_unitario__gt=0), name="detalle_orden_precio_positivo"),
            models.CheckConstraint(condition=Q(subtotal=F("cantidad") * F("precio_unitario")), name="detalle_orden_subtotal_correcto"),
            models.UniqueConstraint(fields=["orden", "solicitud"], name="uq_detalle_orden_solicitud"),
            ]

    def clean(self):
        super().clean()

        errores = {}

        if self.solicitud_id:
            solicitud = self.solicitud

            if (
                self.producto_id
                and solicitud.producto_id != self.producto_id
            ):
                errores["solicitud"] = (
                    "La solicitud no corresponde al producto."
                )

            if (
                self.orden_id
                and solicitud.comprador_id != self.orden.usuario_id
            ):
                errores["orden"] = (
                    "La orden pertenece a otro comprador."
                )

            if (
                self.cantidad is not None
                and self.cantidad > solicitud.cantidad
            ):
                errores["cantidad"] = (
                    "No puede superar la cantidad solicitada."
                )

        if self.cantidad is not None and self.precio_unitario is not None:
            esperado = self.cantidad * self.precio_unitario

            if self.subtotal != esperado:
                errores["subtotal"] = (
                    "El subtotal debe ser cantidad por precio unitario."
                )

        if self.orden_id:
            orden = self.orden
            es_orden_pago = orden.orden_origen_id is not None

            if not es_orden_pago and self.detalle_origen_id is not None:
                errores["detalle_origen"] = (
                    "Un detalle inicial no puede tener detalle de origen."
                )

            elif es_orden_pago and self.detalle_origen_id is None:
                errores["detalle_origen"] = (
                    "Un detalle de pago debe indicar su detalle inicial."
                )

            elif es_orden_pago:
                if self.pk and self.detalle_origen_id == self.pk:
                    errores["detalle_origen"] = (
                        "Un detalle no puede ser su propio origen."
                    )
                else:
                    origen = self.detalle_origen

                    if origen.detalle_origen_id is not None:
                        errores["detalle_origen"] = (
                            "El origen debe ser un detalle inicial."
                        )

                    elif origen.orden_id != orden.orden_origen_id:
                        errores["detalle_origen"] = (
                            "El detalle no pertenece a la orden inicial indicada."
                        )

                    else:
                        campos_copiados = [
                            "producto_id",
                            "solicitud_id",
                            "cantidad",
                            "precio_unitario",
                            "subtotal",
                            "nombre_producto",
                            "descripcion_producto",
                        ]

                        if any(
                            getattr(self, campo) != getattr(origen, campo)
                            for campo in campos_copiados
                        ):
                            errores["detalle_origen"] = (
                                "Los datos de la copia deben coincidir "
                                "con el detalle inicial."
                            )

        if errores:
            raise ValidationError(errores)
                
    def __str__(self):
        return f"Detalle orden {self.pk}"


class Pago(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "Pendiente", "Pendiente"
        PROCESANDO = "Procesando", "Procesando"
        APROBADO = "Aprobado", "Aprobado"
        RECHAZADO = "Rechazado", "Rechazado"
        CANCELADO = "Cancelado", "Cancelado"
        REEMBOLSADO = "Reembolsado", "Reembolsado"

    orden = models.ForeignKey(OrdenCompra, on_delete=models.PROTECT, related_name="pagos", db_column="id_orden")
    monto = models.PositiveIntegerField()
    fecha_pago = models.DateTimeField(default=timezone.now)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.PENDIENTE)

    class Meta:
        db_table = "pago"
        verbose_name = "Pago"
        verbose_name_plural = "Pagos"
        constraints = [models.CheckConstraint(condition=Q(monto__gt=0), name="pago_monto_positivo")]

    def __str__(self):
        return f"Pago {self.pk}"


class TransaccionPago(models.Model):
    class Estado(models.TextChoices):
        INICIADA = "Iniciada", "Iniciada"
        PROCESANDO = "Procesando", "Procesando"
        EXITOSA = "Exitosa", "Exitosa"
        FALLIDA = "Fallida", "Fallida"
        CANCELADA = "Cancelada", "Cancelada"

    pasarela = models.ForeignKey(PasarelaPago, on_delete=models.PROTECT, related_name="transacciones", db_column="id_pasarela")
    pago = models.ForeignKey(Pago, on_delete=models.PROTECT, related_name="transacciones", db_column="id_pago")
    codigo_referencia = models.CharField(max_length=150)
    fecha = models.DateTimeField(default=timezone.now)
    resultado = models.CharField(max_length=255)
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.INICIADA)

    class Meta:
        db_table = "transaccion_pago"
        verbose_name = "Transaccion de Pago"
        verbose_name_plural = "Transacciones de Pagos"
        
        constraints = [
            models.UniqueConstraint(fields=["pasarela", "codigo_referencia"],name="uq_pasarela_referencia")
        ]
        
    def __str__(self):
        return f"Transacción {self.pk}"