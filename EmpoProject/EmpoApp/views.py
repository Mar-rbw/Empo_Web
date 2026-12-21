from django.shortcuts import render, get_object_or_404, render, redirect 
from django.http import Http404, HttpResponseBadRequest
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.db.models import Count, OuterRef, Q, Subquery, Sum, Prefetch

from django.core.paginator import Paginator
from django.core.exceptions import ValidationError, PermissionDenied

from django.contrib.auth.models import Group
from django.contrib.auth import get_user_model

from django.contrib.auth.decorators import permission_required
from django.views.decorators.http import require_safe, require_http_methods, require_POST

from .form import (FiltroProductoForm, AgregarCarritoForm,
                   RegistroForm, PerfilUsuarioForm,
                   AccionCarritoForm, AsignarEtiquetasForm,
                   ProductoForm,NuevaOrdenForm,
                   EtiquetaForm, CategoriaForm)

from .models import (Producto, Etiqueta,
                    OrdenCompra, PerfilUsuario,
                    DetalleCarrito, CarritoCompra,
                    DetalleOrden, Solicitud,
                    Pago, EtiquetaProducto,
                    PasarelaPago, MetodoPago,
                    Categoria)

from security.exigir_usuario_activo import exigir_usuario_activo
from security.roles_required import roles_required
from security.responder_solicitud import responder_solicitud
from security.exigir_vendedor_activo import exigir_vendedor_activo

from urllib.parse import urlencode
from django.utils import timezone
from security import descontar_stock
from security.responder_solicitud import responder_solicitud
from django.contrib.auth import logout
from security.aprobar_pago import aprobar_pago
import logging




logger = logging.getLogger(__name__)


# Create your views here.
def playground(request):
    return render(request, "playground.html")

def error_403(request, exception=None):
    return render(request, "403.html", status=403)

def error_404(request, exception=None):
    return render(request, "errors/404.html", status=404)

def error_csrf(request, reason=""):
    return render(request, "errors/csrf.html", status=403)

def error_500(request):
    return render(None, "errors/500.html", status=500)

def _procesar_registro(request, usuario_form, perfil_form):
    """Valida y guarda la cuenta junto con su perfil."""

    usuario_valido = usuario_form.is_valid()
    perfil_valido = perfil_form.is_valid()

    if not usuario_valido or not perfil_valido:
        return None

    try:
        with transaction.atomic():
            grupo = Group.objects.get(name="Compradores")
            usuario = usuario_form.save()

            perfil = perfil_form.save(commit=False)
            perfil.usuario = usuario
            perfil.rol = PerfilUsuario.Rol.COMPRADOR
            perfil.estado = PerfilUsuario.Estado.ACTIVO

            perfil.full_clean()
            perfil.save()

            usuario.groups.add(grupo)

    except Group.DoesNotExist:
        logger.error(
            "Registro no disponible: falta el grupo Compradores."
        )
        usuario_form.add_error(
            None,
            "No podemos completar el registro en este momento.",
        )

    except ValidationError:
        usuario_form.add_error(
            None,
            "No se pudo crear la cuenta. Revisa los datos ingresados.",
        )

    except IntegrityError:
        logger.warning(
            "Registro rechazado por conflicto de integridad."
        )
        usuario_form.add_error(
            None,
            "No se pudo crear la cuenta con esos datos.",
        )

    else:
        messages.success(
            request,
            "Cuenta creada correctamente. Ya puedes iniciar sesión.",
        )
        return redirect("login")

    return None


@require_http_methods(["GET", "POST"])
def registrar(request):
    if request.user.is_authenticated:
        return redirect("home")

    datos = request.POST if request.method == "POST" else None

    usuario_form = RegistroForm(datos)
    perfil_form = PerfilUsuarioForm(
    data=datos,
    files=request.FILES if request.method == "POST" else None,
    prefix="perfil",
)

    if request.method == "POST":
        response = _procesar_registro(
            request,
            usuario_form,
            perfil_form,
        )

        if response is not None:
            return response

    return render(
        request,
        "signin.html",
        {
            "form": usuario_form,
            "perfil_form": perfil_form,
        },
    )


@require_safe
def home(request):
    productos_publicos = Producto.objects.filter(
        estado=Producto.Estado.ACTIVO,
        stock__gt=0,
        vendedor__is_active=True,
        vendedor__perfil__estado="Activo",
        vendedor__perfil__rol="Vendedor",
    )

    recientes = productos_publicos.order_by(
        "-fecha_publicacion",
        "-id",
    )[:4]

    formulario = FiltroProductoForm(
        request.GET,
        initial={"orden": "recientes"},
    )

    productos = productos_publicos

    ordenamientos = {
        "recientes": ("-fecha_publicacion", "-id"),
        "antiguos": ("fecha_publicacion", "id"),
        "precio_asc": ("precio", "id"),
        "precio_desc": ("-precio", "-id"),
    }

    orden = "recientes"

    if formulario.is_valid():
        categoria = formulario.cleaned_data["categoria"]
        orden = formulario.cleaned_data["orden"] or "recientes"

        if categoria is not None:
            productos = productos.filter(categoria=categoria)
    else:
        productos = productos.none()

    productos = productos.order_by(*ordenamientos[orden])

    pagina = Paginator(productos, 20).get_page(
        request.GET.get("page")
    )

    parametros = request.GET.copy()
    parametros.pop("page", None)

    contexto = {
        "filtro_form": formulario,
        "productos_recientes": recientes,
        "page_obj": pagina,
        "parametros_filtro": parametros.urlencode(),
        "total_productos": productos_publicos.count(),
        "total_etiquetas": Etiqueta.objects.filter(
            productos_asignados__producto__in=productos_publicos,
        ).distinct().count(),
        "total_pedidos": OrdenCompra.objects.filter(
            estado=OrdenCompra.Estado.PAGADA,
        ).count(),
    }

    return render(request, "home.html", contexto)


@require_safe
def listado_producto(request):
    datos = request.GET.copy()
    

    if not datos.get("orden"):
        datos["orden"] = "recientes"

    filtro_form = FiltroProductoForm(datos)

    productos = (
        Producto.objects
        .filter(
            estado=Producto.Estado.ACTIVO,
            stock__gt=0,
            vendedor__is_active=True,
            vendedor__perfil__estado=PerfilUsuario.Estado.ACTIVO,
            vendedor__perfil__rol=PerfilUsuario.Rol.VENDEDOR,
        )
        .select_related("categoria", "vendedor")
    )

    ordenamientos = {
        "recientes": ("-fecha_publicacion", "-id"),
        "antiguos": ("fecha_publicacion", "id"),
        "precio_asc": ("precio", "id"),
        "precio_desc": ("-precio", "-id"),
    }

    orden = "recientes"

    if filtro_form.is_valid():
        categoria = filtro_form.cleaned_data["categoria"]
        orden = filtro_form.cleaned_data["orden"]

        if categoria is not None:
            productos = productos.filter(categoria=categoria)
    else:
        productos = productos.none()

    productos = productos.order_by(*ordenamientos[orden])

    paginator = Paginator(productos, 20)
    page_obj = paginator.get_page(request.GET.get("page"))

    parametros = {
        "categoria": request.GET.get("categoria", ""),
        "orden": request.GET.get("orden") or "recientes",
    }

    return render(
        request,
        "listadoProducto.html",
        {
            "filtro_form": filtro_form,
            "page_obj": page_obj,
            "parametros_filtro": urlencode(parametros),
        },
    )


@require_safe
def detalle_producto(request):
    try:
        producto_id = int(request.GET.get("producto_id", ""))

        if producto_id <= 0:
            raise ValueError

    except (TypeError, ValueError) as exc:
        raise Http404("Producto no encontrado.") from exc

    producto = get_object_or_404(
        Producto.objects
        .select_related(
            "categoria",
            "vendedor__perfil",
        )
        .prefetch_related("etiquetas_asignadas__etiqueta"),
        pk=producto_id,
        estado=Producto.Estado.ACTIVO,
        stock__gt=0,
        vendedor__is_active=True,
        vendedor__perfil__estado=PerfilUsuario.Estado.ACTIVO,
        vendedor__perfil__rol=PerfilUsuario.Rol.VENDEDOR,
    )

    es_propietario = (
        request.user.is_authenticated
        and request.user.pk == producto.vendedor_id
    )

    puede_agregar = False

    if request.user.is_authenticated and not es_propietario:
        puede_agregar = (
            request.user.is_active
            and PerfilUsuario.objects.filter(
                usuario=request.user,
                estado=PerfilUsuario.Estado.ACTIVO,
            ).exists()
        )

    formulario = AgregarCarritoForm(stock=producto.stock)

    return render(
        request,
        "detalleProducto.html",
        {
            "producto": producto,
            "vendedor": producto.vendedor,
            "perfil_vendedor": producto.vendedor.perfil,
            "cantidad_form": formulario,
            "es_propietario": es_propietario,
            "puede_agregar": puede_agregar,
        },
    )

def _validar_accion_y_permisos(usuario, accion, cantidad):
    """Valida la autenticación, permisos, acción y cantidad inicial."""
    if not usuario.is_authenticated:
        raise PermissionDenied("Acceso no permitido.")

    permisos = {
        "agregar": "add_detallecarrito",
        "actualizar": "change_detallecarrito",
        "eliminar": "delete_detallecarrito",
    }

    if accion not in permisos:
        raise ValidationError("Acción no válida.")

    app_label = DetalleCarrito._meta.app_label
    if not usuario.has_perm(f"{app_label}.{permisos[accion]}"):
        raise PermissionDenied("No tienes permiso para realizar esta acción.")

    if accion != "eliminar" and (
        isinstance(cantidad, bool)
        or not isinstance(cantidad, int)
        or cantidad <= 0
    ):
        raise ValidationError("Cantidad inválida.")


def _obtener_producto_disponible(producto_id, usuario_pk):
    """Busca, bloquea y valida la disponibilidad del producto."""
    producto = get_object_or_404(
        Producto.objects.select_for_update(),
        pk=producto_id,
    )

    if producto.vendedor_id == usuario_pk:
        raise ValidationError("No puedes agregar tus propios productos.")

    vendedor_disponible = PerfilUsuario.objects.filter(
        usuario_id=producto.vendedor_id,
        usuario__is_active=True,
        rol=PerfilUsuario.Rol.VENDEDOR,
        estado=PerfilUsuario.Estado.ACTIVO,
    ).exists()

    if (
        producto.estado != Producto.Estado.ACTIVO
        or producto.stock <= 0
        or not vendedor_disponible
    ):
        raise ValidationError("El producto no está disponible.")

    return producto


@transaction.atomic
def modificar_carrito(
    *,
    usuario,
    accion,
    producto_id,
    cantidad=None,
):
    _validar_accion_y_permisos(usuario, accion, cantidad)

    User = get_user_model()
    usuario = User.objects.select_for_update().get(pk=usuario.pk)
    exigir_usuario_activo(usuario)

    carrito = (
        CarritoCompra.objects.select_for_update()
        .filter(
            comprador=usuario,
            estado=CarritoCompra.Estado.ACTIVO,
        )
        .order_by("pk")
        .first()
    )

    if accion == "eliminar":
        if carrito is None:
            raise ValidationError("El carrito está vacío.")
        detalle = get_object_or_404(
            DetalleCarrito,
            carrito=carrito,
            producto_id=producto_id,
        )
        detalle.delete()
        return

    producto = _obtener_producto_disponible(producto_id, usuario.pk)

    if carrito is None:
        if accion == "actualizar":
            raise ValidationError("El carrito está vacío.")
        carrito = CarritoCompra.objects.create(
            comprador=usuario,
            estado=CarritoCompra.Estado.ACTIVO,
        )

    detalle = DetalleCarrito.objects.filter(
        carrito=carrito,
        producto=producto,
    ).first()

    if accion == "actualizar" and detalle is None:
        raise ValidationError("El producto no está en tu carrito.")

    if accion == "agregar":
        cantidad_actual = detalle.cantidad if detalle else 0
        nueva_cantidad = cantidad + cantidad_actual
    else:
        nueva_cantidad = cantidad

    if nueva_cantidad > producto.stock:
        raise ValidationError("La cantidad total supera el stock disponible.")

    if detalle is None:
        detalle = DetalleCarrito(carrito=carrito, producto=producto)

    detalle.cantidad = nueva_cantidad
    detalle.precio_unitario = producto.precio
    detalle.full_clean()
    detalle.save()


def _procesar_post_carrito(request):
    """Procesa el envio del formulario POST para modificar el carrito."""
    formulario = AccionCarritoForm(request.POST)

    if not formulario.is_valid():
        for errores in formulario.errors.values():
            for error in errores:
                messages.error(request, error)
        return redirect("carrito_compra")

    try:
        modificar_carrito(
            usuario=request.user,
            **formulario.cleaned_data,
        )
    except ValidationError as exc:
        for mensaje in exc.messages:
            messages.error(request, mensaje)
    except IntegrityError:
        messages.error(
            request,
            "No se pudo actualizar el carrito. Inténtalo nuevamente.",
        )
    else:
        messages.success(request, "Carrito actualizado correctamente.")

    return redirect("carrito_compra")


@roles_required(
    PerfilUsuario.Rol.COMPRADOR,
    PerfilUsuario.Rol.VENDEDOR
)
@permission_required(
    f"{CarritoCompra._meta.app_label}.view_carritocompra",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def carrito_compra(request):
    if request.method == "POST":
        return _procesar_post_carrito(request)

    carrito = (
        CarritoCompra.objects
        .filter(
            comprador=request.user,
            estado=CarritoCompra.Estado.ACTIVO,
        )
        .order_by("pk")
        .first()
    )

    detalles = []
    total = 0

    if carrito is not None:
        detalles = list(
            carrito.detalles
            .select_related("producto__vendedor")
            .order_by("pk")
        )
        for detalle in detalles:
            detalle.subtotal_estimado = (
                detalle.cantidad * detalle.precio_unitario
            )
            total += detalle.subtotal_estimado

    return render(
        request,
        "carritoCompra.html",
        {
            "carrito": carrito,
            "detalles": detalles,
            "total": total,
        },
    )


@roles_required(
    PerfilUsuario.Rol.COMPRADOR,
    PerfilUsuario.Rol.VENDEDOR,
)
@permission_required(
    (
        f"{OrdenCompra._meta.app_label}.view_ordencompra",
        f"{Solicitud._meta.app_label}.view_solicitud",
        f"{DetalleOrden._meta.app_label}.view_detalleorden",
    ),
    raise_exception=True,
)
@require_safe
def dashboard_comprador(request):
    ordenes_usuario = OrdenCompra.objects.filter(
        usuario=request.user,
    )

    detalles_usuario = DetalleOrden.objects.filter(
        orden__usuario=request.user,
    )

    unidades_en_transito = (
        detalles_usuario
        .filter(
            orden__estado=OrdenCompra.Estado.PAGADA,
            estado=DetalleOrden.Estado.ENVIADO,
        )
        .aggregate(total=Sum("cantidad"))["total"]
        or 0
    )

    unidades_entregadas = (
        detalles_usuario
        .filter(
            orden__estado=OrdenCompra.Estado.PAGADA,
            estado=DetalleOrden.Estado.ENTREGADO,
        )
        .aggregate(total=Sum("cantidad"))["total"]
        or 0
    )

    ordenes_pendientes = ordenes_usuario.filter(
        orden_origen__isnull=False,
        estado__in=[OrdenCompra.Estado.PENDIENTE_PAGO, OrdenCompra.Estado.PROCESANDO],
    ).count()

    # Más reciente por fecha de solicitud, no por fecha de aprobación.
    solicitud_aceptada = (
        Solicitud.objects
        .filter(
            comprador=request.user,
            estado=Solicitud.Estado.ACEPTADA,
        )
        .select_related("producto__vendedor")
        .order_by("-fecha", "-id")
        .first()
    )

    detalles_para_listado = (
        DetalleOrden.objects
        .select_related("producto__vendedor")
        .order_by("pk")
    )

    ordenes = (
        ordenes_usuario
        .prefetch_related(
            Prefetch(
                "detalles",
                queryset=detalles_para_listado,
                to_attr="detalles_dashboard",
            )
        )
        .order_by("-fecha", "-id")
    )

    page_obj = Paginator(ordenes, 10).get_page(
        request.GET.get("page")
    )

    # Porcentajes visuales, no mediciones de tiempo.
    avances = {
        DetalleOrden.Estado.PENDIENTE: 0,
        DetalleOrden.Estado.CONFIRMADO: 25,
        DetalleOrden.Estado.PREPARANDO: 50,
        DetalleOrden.Estado.ENVIADO: 75,
        DetalleOrden.Estado.ENTREGADO: 100,
    }

    for orden in page_obj:
        for detalle in orden.detalles_dashboard:
            detalle.avance = avances.get(detalle.estado)

    return render(
        request,
        "dashboardComprador.html",
        {
            "unidades_en_transito": unidades_en_transito,
            "unidades_entregadas": unidades_entregadas,
            "ordenes_pendientes": ordenes_pendientes,
            "solicitud_aceptada": solicitud_aceptada,
            "page_obj": page_obj,
        },
    )


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    (
        f"{Solicitud._meta.app_label}.view_solicitud",
        f"{DetalleOrden._meta.app_label}.view_detalleorden",
    ),
    raise_exception=True,
)
@require_safe
def dashboard_vendedor(request):
    hoy = timezone.localdate()
    inicio_mes = hoy.replace(day=1)

    pendientes = (
        Solicitud.objects
        .filter(
            producto__vendedor=request.user,
            estado=Solicitud.Estado.PENDIENTE,
        )
        .select_related(
            "producto",
            "comprador__perfil",
        )
        .order_by("fecha", "id")
    )

    # Una línea corresponde a un producto dentro de una orden.
    lineas_pagadas = (
        DetalleOrden.objects
        .filter(
            producto__vendedor=request.user,
            orden__estado=OrdenCompra.Estado.PAGADA,
        )
        .exclude(
            estado__in=[
                DetalleOrden.Estado.CANCELADO,
                DetalleOrden.Estado.REEMBOLSADO,
            ]
        )
    )

    resumen = lineas_pagadas.aggregate(
        por_preparar=Count(
            "pk",
            filter=Q(estado__in=[
                DetalleOrden.Estado.PENDIENTE,
                DetalleOrden.Estado.CONFIRMADO,
            ]),
        ),
        preparando=Count(
            "pk",
            filter=Q(estado=DetalleOrden.Estado.PREPARANDO),
        ),
        enviados=Count(
            "pk",
            filter=Q(estado=DetalleOrden.Estado.ENVIADO),
        ),
        entregados=Count(
            "pk",
            filter=Q(estado=DetalleOrden.Estado.ENTREGADO),
        ),
    )

    # Evita multiplicar importes al relacionar varios pagos.
    primer_pago_aprobado = (
        Pago.objects
        .filter(
            orden_id=OuterRef("orden_id"),
            estado=Pago.Estado.APROBADO,
        )
        .order_by("fecha_pago", "id")
        .values("fecha_pago")[:1]
    )

    ventas_mes = (
        lineas_pagadas
        .annotate(
            fecha_cobro=Subquery(primer_pago_aprobado),
        )
        .filter(
            fecha_cobro__date__gte=inicio_mes,
            fecha_cobro__date__lte=hoy,
        )
        .aggregate(total=Sum("subtotal", default=0))["total"]
    )

    page_obj = Paginator(pendientes, 10).get_page(
        request.GET.get("page")
    )

    app_label = Producto._meta.app_label

    return render(
        request,
        "dashboardVendedor.html",
        {
            "ventas_mes": ventas_mes,
            "resumen": resumen,
            "total_pendientes": page_obj.paginator.count,
            "page_obj": page_obj,
            "puede_crear_producto": request.user.has_perm(
                f"{app_label}.add_producto"
            ),
            "puede_responder": request.user.has_perm(
                f"{Solicitud._meta.app_label}.change_solicitud"
            ),
        },
    )
    

@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Solicitud._meta.app_label}.change_solicitud",
    raise_exception=True,
)
@require_POST
def responder_solicitud_view(request, solicitud_id):
    accion = request.POST.get("accion")

    if accion not in {"aceptar", "rechazar"}:
        return HttpResponseBadRequest("Acción no válida.")

    try:
        responder_solicitud(
            vendedor=request.user,
            solicitud_id=solicitud_id,
            aceptar=accion == "aceptar",
        )
    except ValidationError as exc:
        for mensaje in exc.messages:
            messages.error(request, mensaje)
    else:
        messages.success(
            request,
            "Solicitud respondida correctamente.",
        )

    return redirect("dashboard_vendedor")


@require_safe
def lista_etiqueta(request):
    etiquetas = Etiqueta.objects.order_by("nombre")

    return render(
        request,
        "listaEtiqueta.html",
        {"etiquetas": etiquetas},
    )




@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Etiqueta._meta.app_label}.add_etiqueta",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def crear_etiqueta(request):
    form = EtiquetaForm(
        request.POST if request.method == "POST" else None,
    )

    if request.method == "POST" and form.is_valid():
        form.save()

        messages.success(
            request,
            "Etiqueta creada correctamente.",
        )
        return redirect("lista_etiqueta")

    return render(
        request,
        "crearEtiqueta.html",
        {"form": form},
    )


@transaction.atomic
def asignar_etiquetas(*, vendedor, producto_id, etiquetas_ids):
    exigir_vendedor_activo(vendedor)

    permiso = (
        f"{EtiquetaProducto._meta.app_label}.add_etiquetaproducto"
    )

    if not vendedor.has_perm(permiso):
        raise PermissionDenied("No puedes asignar etiquetas.")

    producto = get_object_or_404(
        Producto.objects.select_for_update(),
        pk=producto_id,
        vendedor=vendedor,
    )

    seleccionadas = set(etiquetas_ids)

    existentes = set(
        Etiqueta.objects
        .filter(pk__in=seleccionadas)
        .values_list("pk", flat=True)
    )

    if not seleccionadas or existentes != seleccionadas:
        raise ValidationError(
            "Selecciona etiquetas válidas."
        )

    actuales = set(
        EtiquetaProducto.objects
        .filter(producto=producto)
        .values_list("etiqueta_id", flat=True)
    )

    if len(actuales | seleccionadas) > 5:
        raise ValidationError(
            "El producto no puede tener más de cinco etiquetas."
        )

    nuevas = seleccionadas - actuales

    for etiqueta_id in sorted(nuevas):
        asignacion = EtiquetaProducto(
            producto=producto,
            etiqueta_id=etiqueta_id,
        )
        asignacion.full_clean()
        asignacion.save()

    return len(nuevas)


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{EtiquetaProducto._meta.app_label}.add_etiquetaproducto",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def asignar_etiquetas_producto(request, producto_id):
    producto = get_object_or_404(
        Producto,
        pk=producto_id,
        vendedor=request.user,
    )

    form = AsignarEtiquetasForm(
        request.POST if request.method == "POST" else None,
    )

    if request.method == "POST" and form.is_valid():
        try:
            cantidad = asignar_etiquetas(
                vendedor=request.user,
                producto_id=producto.pk,
                etiquetas_ids=[
                    etiqueta.pk
                    for etiqueta in form.cleaned_data["etiquetas"]
                ],
            )

        except ValidationError as exc:
            for mensaje in exc.messages:
                form.add_error(None, mensaje)

        else:
            messages.success(
                request,
                f"Se agregaron {cantidad} etiquetas.",
            )
            return redirect(
                "asignar_etiquetas_producto",
                producto_id=producto.pk,
            )

    asignadas = (
        producto.etiquetas_asignadas
        .select_related("etiqueta")
        .order_by("etiqueta__nombre")
    )

    return render(
        request,
        "asignarEtiquetasProducto.html",
        {
            "producto": producto,
            "form": form,
            "asignadas": asignadas,
        },
    )



@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Producto._meta.app_label}.view_producto",
    raise_exception=True,
)
@require_safe
def lista_producto_vendedor(request):
    productos = (
        Producto.objects
        .filter(vendedor=request.user)
        .select_related("categoria")
        .order_by("-fecha_publicacion", "-id")
    )

    page_obj = Paginator(productos, 20).get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "listaProductoVendedor.html",
        {"page_obj": page_obj},
    )


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Producto._meta.app_label}.add_producto",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def crear_producto(request):
    producto = Producto(vendedor=request.user)

    form = ProductoForm(
        data=request.POST if request.method == "POST" else None,
        files=request.FILES if request.method == "POST" else None,
        instance=producto,
    )

    if request.method == "POST" and form.is_valid():
        producto = form.save(commit=False)

        try:
            producto.full_clean()
        except ValidationError as exc:
            if hasattr(exc, "error_dict"):
                for campo, errores in exc.error_dict.items():
                    destino = campo if campo in form.fields else None

                    for error in errores:
                        form.add_error(destino, error)
            else:
                form.add_error(None, exc)
        else:
            producto.save()
            messages.success(
                request,
                "Producto creado correctamente.",
            )
            return redirect("lista_producto_vendedor")

    return render(
        request,
        "crearProducto.html",
        {"form": form},
    )


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Producto._meta.app_label}.change_producto",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def modificar_producto(request, producto_id):
    producto = get_object_or_404(
        Producto,
        pk=producto_id,
        vendedor=request.user,
    )

    form = ProductoForm(
        data=request.POST if request.method == "POST" else None,
        files=request.FILES if request.method == "POST" else None,
        instance=producto,
    )

    if request.method == "POST" and form.is_valid():
        form.save()

        messages.success(
            request,
            "Producto actualizado correctamente.",
        )
        return redirect("lista_producto_vendedor")

    return render(
        request,
        "modificarProducto.html",
        {
            "form": form,
            "producto": producto,
        },
    )


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Producto._meta.app_label}.change_producto",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def borrar_producto(request, producto_id):
    producto = get_object_or_404(
        Producto,
        pk=producto_id,
        vendedor=request.user,
    )

    if request.method == "POST":
        if producto.estado != Producto.Estado.INACTIVO:
            producto.estado = Producto.Estado.INACTIVO
            producto.save(update_fields=["estado"])

        messages.success(
            request,
            "Producto desactivado correctamente.",
        )
        return redirect("lista_producto_vendedor")

    return render(
        request,
        "borrarProducto.html",
        {"producto": producto},
    )


@roles_required(
    PerfilUsuario.Rol.COMPRADOR,
    PerfilUsuario.Rol.VENDEDOR,
)
@permission_required(
    f"{Solicitud._meta.app_label}.view_solicitud",
    raise_exception=True,
)
@require_safe
def lista_solicitudes_comprador(request):
    solicitudes = (
        Solicitud.objects
        .filter(comprador=request.user)
        .select_related("producto__vendedor")
        .order_by("-fecha", "-id")
    )

    page_obj = Paginator(solicitudes, 10).get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "listaSolicitudesComprador.html",
        {"page_obj": page_obj},
    )


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(
    f"{Solicitud._meta.app_label}.view_solicitud",
    raise_exception=True,
)
@require_safe
def lista_solicitudes_vendedor(request):
    solicitudes = (
        Solicitud.objects
        .filter(producto__vendedor=request.user)
        .select_related("producto", "comprador")
        .order_by("-fecha", "-id")
    )

    page_obj = Paginator(solicitudes, 10).get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "listaSolicitudesVendedor.html",
        {
            "page_obj": page_obj,
            "puede_responder": request.user.has_perm(
                f"{Solicitud._meta.app_label}.change_solicitud"
            ),
        },
    )



@roles_required(
    PerfilUsuario.Rol.COMPRADOR,
    PerfilUsuario.Rol.VENDEDOR,
)
@permission_required(
    f"{OrdenCompra._meta.app_label}.view_ordencompra",
    raise_exception=True,
)
@require_safe
def lista_ordenes_compra(request):
    ordenes = (
        OrdenCompra.objects
        .filter(usuario=request.user)
        .select_related("metodo_pago", "pasarela")
        .order_by("-fecha", "-id")
    )

    page_obj = Paginator(ordenes, 10).get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "listaOrdenCompra.html",
        {"page_obj": page_obj},
    )



@transaction.atomic
def crear_orden_desde_solicitudes(
    *,
    comprador,
    solicitudes_ids
):
    exigir_usuario_activo(comprador)

    permiso = f"{OrdenCompra._meta.app_label}.add_ordencompra"

    if not comprador.has_perm(permiso):
        raise PermissionDenied("No puedes crear órdenes.")

    ids = set(solicitudes_ids)

    if not ids:
        raise ValidationError(
            "Selecciona al menos una solicitud."
        )

    # Bloquear solicitudes sin un JOIN a la relación opcional.
    solicitudes = list(
        Solicitud.objects
        .select_for_update()
        .filter(
            pk__in=ids,
            comprador=comprador,
            estado=Solicitud.Estado.ACEPTADA,
        )
        .order_by("pk")
    )

    if len(solicitudes) != len(ids):
        raise ValidationError(
            "Alguna solicitud ya no está disponible."
        )

    if DetalleOrden.objects.filter(
        solicitud_id__in=ids,
    ).exists():
        raise ValidationError(
            "Alguna solicitud ya pertenece a una orden."
        )

    productos = {
        producto.pk: producto
        for producto in (
            Producto.objects
            .select_for_update()
            .filter(
                pk__in={
                    solicitud.producto_id
                    for solicitud in solicitudes
                }
            )
            .order_by("pk")
        )
    }

    cantidades_por_producto = {}

    for solicitud in solicitudes:
        producto = productos[solicitud.producto_id]

        if producto.vendedor_id == comprador.pk:
            raise ValidationError(
                "No puedes comprar tus propios productos."
            )

        vendedor_activo = PerfilUsuario.objects.filter(
            usuario_id=producto.vendedor_id,
            usuario__is_active=True,
            rol=PerfilUsuario.Rol.VENDEDOR,
            estado=PerfilUsuario.Estado.ACTIVO,
        ).exists()

        if (
            producto.estado != Producto.Estado.ACTIVO
            or not vendedor_activo
        ):
            raise ValidationError(
                f"El producto {producto.nombre} no está disponible."
            )

        cantidades_por_producto[producto.pk] = (
            cantidades_por_producto.get(producto.pk, 0)
            + solicitud.cantidad
        )

    # Comprobar la suma, por si hay varias solicitudes
    # aceptadas para el mismo producto.
    for producto_id, cantidad in cantidades_por_producto.items():
        producto = productos[producto_id]

        if cantidad > producto.stock:
            raise ValidationError(
                f"Stock insuficiente para {producto.nombre}."
            )

    total = sum(
        solicitud.cantidad
        * productos[solicitud.producto_id].precio
        for solicitud in solicitudes
    )

    orden = OrdenCompra(
        usuario=comprador,
        estado=OrdenCompra.Estado.PENDIENTE,
        total=total,
    )
    orden.full_clean()
    orden.save()

    for solicitud in solicitudes:
        producto = productos[solicitud.producto_id]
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

    return orden


@transaction.atomic
def crear_orden_pago(
    *,
    comprador,
    orden_inicial_id,
    detalles_ids,
    metodo_pago_id,
    pasarela_id,
):
    exigir_usuario_activo(comprador)

    permiso = f"{OrdenCompra._meta.app_label}.add_ordencompra"

    if not comprador.has_perm(permiso):
        raise PermissionDenied("No puedes crear órdenes.")

    # Bloquear el origen coordina la generación de sus órdenes de pago.
    orden_inicial = get_object_or_404(
        OrdenCompra.objects.select_for_update(),
        pk=orden_inicial_id,
        usuario=comprador,
        orden_origen__isnull=True,
    )

    if orden_inicial.estado == OrdenCompra.Estado.CANCELADA:
        raise ValidationError("La orden inicial está cancelada.")

    ids = set(detalles_ids)

    if not ids:
        raise ValidationError("Selecciona al menos un producto.")

    detalles = list(
        DetalleOrden.objects
        .select_for_update()
        .filter(
            pk__in=ids,
            orden=orden_inicial,
            detalle_origen__isnull=True,
        )
        .order_by("pk")
    )

    if len(detalles) != len(ids):
        raise ValidationError(
            "Algún detalle no pertenece a esta orden inicial."
        )

    if DetalleOrden.objects.filter(
        detalle_origen_id__in=ids,
    ).exists():
        raise ValidationError(
            "Algún producto ya tiene una orden de pago."
        )

    solicitudes = {
        solicitud.pk: solicitud
        for solicitud in (
            Solicitud.objects
            .select_for_update()
            .filter(
                pk__in={
                    detalle.solicitud_id
                    for detalle in detalles
                }
            )
            .order_by("pk")
        )
    }

    productos = {
        producto.pk: producto
        for producto in (
            Producto.objects
            .select_for_update()
            .filter(
                pk__in={
                    detalle.producto_id
                    for detalle in detalles
                }
            )
            .order_by("pk")
        )
    }

    cantidades = {}

    for detalle in detalles:
        solicitud = solicitudes[detalle.solicitud_id]
        producto = productos[detalle.producto_id]

        if detalle.estado in {
            DetalleOrden.Estado.CANCELADO,
            DetalleOrden.Estado.REEMBOLSADO,
        }:
            raise ValidationError(
                "No puedes utilizar detalles cancelados o reembolsados."
            )

        if (
            solicitud.comprador_id != comprador.pk
            or solicitud.producto_id != producto.pk
            or solicitud.estado != Solicitud.Estado.ACEPTADA
        ):
            raise ValidationError(
                "La solicitud no es válida para esta compra."
            )

        if producto.vendedor_id == comprador.pk:
            raise ValidationError(
                "No puedes comprar tus propios productos."
            )

        vendedor_activo = PerfilUsuario.objects.filter(
            usuario_id=producto.vendedor_id,
            usuario__is_active=True,
            rol=PerfilUsuario.Rol.VENDEDOR,
            estado=PerfilUsuario.Estado.ACTIVO,
        ).exists()

        if (
            producto.estado != Producto.Estado.ACTIVO
            or not vendedor_activo
        ):
            raise ValidationError(
                f"{detalle.nombre_producto} no está disponible."
            )

        cantidades[producto.pk] = (
            cantidades.get(producto.pk, 0) + detalle.cantidad
        )

    for producto_id, cantidad in cantidades.items():
        if cantidad > productos[producto_id].stock:
            raise ValidationError(
                "El stock disponible no alcanza para la selección."
            )

    try:
        metodo = MetodoPago.objects.get(
            pk=metodo_pago_id,
            estado=MetodoPago.Estado.ACTIVO,
        )
        pasarela = PasarelaPago.objects.get(
            pk=pasarela_id,
            estado=PasarelaPago.Estado.OPERATIVA,
        )
    except (
        MetodoPago.DoesNotExist,
        PasarelaPago.DoesNotExist,
    ) as exc:
        raise ValidationError(
            "El método o la pasarela ya no están disponibles."
        ) from exc

    orden_pago = OrdenCompra(
        usuario=comprador,
        orden_origen=orden_inicial,
        metodo_pago=metodo,
        pasarela=pasarela,
        estado=OrdenCompra.Estado.PENDIENTE_PAGO,
        total=sum(detalle.subtotal for detalle in detalles),
    )

    orden_pago.full_clean()
    orden_pago.save()

    for origen in detalles:
        copia = DetalleOrden(
            orden=orden_pago,
            detalle_origen=origen,
            producto_id=origen.producto_id,
            solicitud_id=origen.solicitud_id,
            nombre_producto=origen.nombre_producto,
            descripcion_producto=origen.descripcion_producto,
            cantidad=origen.cantidad,
            precio_unitario=origen.precio_unitario,
            subtotal=origen.subtotal,
            estado=DetalleOrden.Estado.PENDIENTE,
        )

        copia.full_clean()
        copia.save()

    return orden_pago

@roles_required(
    PerfilUsuario.Rol.COMPRADOR,
    PerfilUsuario.Rol.VENDEDOR,
)
@permission_required(
    f"{OrdenCompra._meta.app_label}.add_ordencompra",
    raise_exception=True,
)
@require_http_methods(["GET", "POST"])
def crear_nueva_orden(request, orden_id):
    orden_inicial = get_object_or_404(
        OrdenCompra.objects.filter(
            usuario=request.user,
            orden_origen__isnull=True,
        ).exclude(
            estado=OrdenCompra.Estado.CANCELADA,
        ),
        pk=orden_id,
    )

    form = NuevaOrdenForm(
        request.POST if request.method == "POST" else None,
        usuario=request.user,
        orden_inicial=orden_inicial,
    )

    if request.method == "POST" and form.is_valid():
        try:
            orden = crear_orden_pago(
                comprador=request.user,
                orden_inicial_id=orden_inicial.pk,
                detalles_ids=[
                    detalle.pk
                    for detalle in form.cleaned_data["detalles"]
                ],
                metodo_pago_id=form.cleaned_data["metodo_pago"].pk,
                pasarela_id=form.cleaned_data["pasarela"].pk,
            )

        except ValidationError as exc:
            for mensaje in exc.messages:
                form.add_error(None, mensaje)

        except IntegrityError:
            form.add_error(
                None,
                "No se pudo crear la orden. "
                "Actualiza la página y revisa los productos disponibles.",
            )

        else:
            messages.success(
                request,
                f"Orden de pago #{orden.pk} creada correctamente.",
            )
            return redirect("lista_ordenes_compra")

    return render(
        request,
        "crearNuevaOrden.html",
        {
            "form": form,
            "orden_inicial": orden_inicial,
        },
    )
    
@transaction.atomic
def aprobar_pago(*, pago_id):
    pago = Pago.objects.select_for_update().get(pk=pago_id)
    orden = OrdenCompra.objects.select_for_update().get(pk=pago.orden_id)

    if (pago.estado not in {Pago.Estado.PENDIENTE, Pago.Estado.PROCESANDO}
            or orden.estado != OrdenCompra.Estado.PENDIENTE_PAGO):
        raise ValidationError("Este pago no se puede aprobar.")

    for detalle in orden.detalles.order_by("producto_id"):
        descontar_stock(producto_id=detalle.producto_id, cantidad=detalle.cantidad)

    pago.estado = Pago.Estado.APROBADO
    pago.save(update_fields=["estado"])
    orden.estado = OrdenCompra.Estado.PAGADA
    orden.save(update_fields=["estado"])


@roles_required(PerfilUsuario.Rol.COMPRADOR, PerfilUsuario.Rol.VENDEDOR)
@permission_required(f"{Solicitud._meta.app_label}.add_solicitud", raise_exception=True)
@require_POST
def enviar_solicitudes(request):
    try:
        with transaction.atomic():
            get_user_model().objects.select_for_update().get(pk=request.user.pk)
            carrito = (
                CarritoCompra.objects.select_for_update()
                .filter(comprador=request.user, estado=CarritoCompra.Estado.ACTIVO)
                .order_by("pk")
                .first()
            )
            if carrito is None or not carrito.detalles.exists():
                raise ValidationError("Tu carrito está vacío.")

            for d in carrito.detalles.order_by("producto_id"):
                producto = _obtener_producto_disponible(d.producto_id, request.user.pk)
                s = Solicitud(producto=producto, comprador=request.user, cantidad=d.cantidad)
                s.full_clean()
                s.save()

            carrito.estado = CarritoCompra.Estado.CONVERTIDO
            carrito.save(update_fields=["estado"])
    except ValidationError as exc:
        for m in exc.messages:
            messages.error(request, m)
        return redirect("carrito_compra")

    messages.success(request, "Solicitudes enviadas.")
    return redirect("lista_solicitudes_comprador")


@roles_required(PerfilUsuario.Rol.COMPRADOR, PerfilUsuario.Rol.VENDEDOR)
@permission_required(f"{Solicitud._meta.app_label}.add_solicitud", raise_exception=True)
@require_POST
def enviar_solicitudes(request):
    try:
        with transaction.atomic():
            get_user_model().objects.select_for_update().get(pk=request.user.pk)
            carrito = (
                CarritoCompra.objects.select_for_update()
                .filter(comprador=request.user, estado=CarritoCompra.Estado.ACTIVO)
                .order_by("pk").first()
            )
            if carrito is None or not carrito.detalles.exists():
                raise ValidationError("Tu carrito está vacío.")
            for d in carrito.detalles.order_by("producto_id"):
                producto = _obtener_producto_disponible(d.producto_id, request.user.pk)
                s = Solicitud(producto=producto, comprador=request.user, cantidad=d.cantidad)
                s.full_clean()
                s.save()
            carrito.estado = CarritoCompra.Estado.CONVERTIDO
            carrito.save(update_fields=["estado"])
    except ValidationError as exc:
        for m in exc.messages:
            messages.error(request, m)
        return redirect("carrito_compra")
    messages.success(request, "Solicitudes enviadas.")
    return redirect("lista_solicitudes_comprador")


@roles_required(PerfilUsuario.Rol.COMPRADOR, PerfilUsuario.Rol.VENDEDOR)
@permission_required(f"{OrdenCompra._meta.app_label}.add_ordencompra", raise_exception=True)
@require_POST
def crear_orden_inicial(request):
    ids = [int(x) for x in request.POST.getlist("solicitudes") if x.isdigit()]
    try:
        orden = crear_orden_desde_solicitudes(comprador=request.user, solicitudes_ids=ids)
    except ValidationError as exc:
        for m in exc.messages:
            messages.error(request, m)
        return redirect("lista_solicitudes_comprador")
    messages.success(request, f"Orden #{orden.pk} creada. Ahora elige el método de pago.")
    return redirect("crear_nueva_orden", orden_id=orden.pk)


@roles_required(PerfilUsuario.Rol.COMPRADOR, PerfilUsuario.Rol.VENDEDOR)
@permission_required(f"{OrdenCompra._meta.app_label}.add_ordencompra", raise_exception=True)
@require_POST
def pagar_orden(request, orden_id):
    """Pago simulado: crea el Pago, descuenta stock y marca la orden como pagada."""
    orden = get_object_or_404(
        OrdenCompra,
        pk=orden_id,
        usuario=request.user,
        orden_origen__isnull=False,
        estado=OrdenCompra.Estado.PENDIENTE_PAGO,
    )
    try:
        with transaction.atomic():
            pago = Pago.objects.create(orden=orden, monto=orden.total)
            aprobar_pago(pago_id=pago.pk)
    except ValidationError as exc:
        for m in exc.messages:
            messages.error(request, m)
    else:
        messages.success(request, f"Pago de la orden #{orden.pk} aprobado.")
    return redirect("lista_ordenes_compra")


@roles_required(PerfilUsuario.Rol.COMPRADOR, PerfilUsuario.Rol.VENDEDOR)
@require_POST
def cancelar_solicitud(request, solicitud_id):
    with transaction.atomic():
        s = get_object_or_404(
            Solicitud.objects.select_for_update(),
            pk=solicitud_id, comprador=request.user,
        )
        if s.estado != Solicitud.Estado.PENDIENTE:
            messages.error(request, "Solo puedes cancelar solicitudes pendientes.")
        else:
            s.estado = Solicitud.Estado.CANCELADA
            s.save(update_fields=["estado"])
            messages.success(request, "Solicitud cancelada.")
    return redirect("lista_solicitudes_comprador")


@roles_required(PerfilUsuario.Rol.COMPRADOR, PerfilUsuario.Rol.VENDEDOR)
@require_http_methods(["GET", "POST"])
def editar_perfil(request):
    form = PerfilUsuarioForm(
        request.POST or None, request.FILES or None, instance=request.user.perfil
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Perfil actualizado.")
        return redirect("editar_perfil")
    return render(request, "editarPerfil.html", {"form": form})


@roles_required(PerfilUsuario.Rol.VENDEDOR)
@permission_required(f"{Categoria._meta.app_label}.add_categoria", raise_exception=True)
@require_http_methods(["GET", "POST"])
def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Categoría creada.")
        return redirect("crear_producto")
    return render(request, "crearCategoria.html", {"form": form})

from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages

@login_required
@require_POST
def quitar_etiqueta_producto(request, producto_id, etiqueta_id):

    producto = get_object_or_404(
        Producto,
        id=producto_id,
        vendedor=request.user
    )

    asignacion = get_object_or_404(
        EtiquetaProducto,
        producto=producto,
        etiqueta_id=etiqueta_id
    )

    asignacion.delete()

    messages.success(
        request,
        "Etiqueta eliminada del producto correctamente."
    )

    return redirect(
        "asignar_etiquetas_producto",
        producto_id=producto.id
    )
