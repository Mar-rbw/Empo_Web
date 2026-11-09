from django.contrib import admin
from .models import (
    PerfilUsuario, Categoria,
    Producto, Etiqueta,
    EtiquetaProducto, Solicitud,
    MetodoPago, PasarelaPago,
    CarritoCompra, DetalleCarrito,
    OrdenCompra, DetalleOrden,
    Pago, TransaccionPago)

# Nota: Agregar T.atomic https://www.geeksforgeeks.org/python/transaction-atomic-with-django/

class PermisoAdmin(admin.ModelAdmin):
    actions = None

    permitir_crear = False
    permitir_modificar = False
    permitir_eliminar = False

    def has_add_permission(self, request):
        return (
            self.permitir_crear
            and super().has_add_permission(request)
        )

    def has_change_permission(self, request, obj=None):
        return (
            self.permitir_modificar
            and super().has_change_permission(request, obj)
        )

    def has_delete_permission(self, request, obj=None):
        return (
            self.permitir_eliminar
            and super().has_delete_permission(request, obj)
        )


def on_search(fields):
    if not fields:
        return "Puede buscar..."
    
    formatted_fields = []
    for field in fields:
        clean_field = field.replace("__", " ").replace("_", " ")
        formatted_fields.append(clean_field)
        
    return f"Puede buscar por: {', '.join(formatted_fields)}."
        

admin.site.site_header = "Administración Empo"
admin.site.site_title = "Empo"
admin.site.index_title = "Panel de gestión"


class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ("id","usuario",
                    "rut", "celular",
                    "direccion", "telefono_fijo",
                    "rol", "estado",
                    "rutaImagen")
    list_filter = ["estado", "rol"]
    search_fields = ["usuario__username", "usuario__email", "rut", "telefono_fijo"]
    ordering = ["-id"]
    list_per_page = 30
    search_help_text = on_search(search_fields)
    list_select_related = ["usuario"]
    
    def get_readonly_fields(self, request, obj=None):
        campos = super().get_readonly_fields(request, obj)

        if obj is not None:
            return [*campos, "usuario"]

        return campos

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id","nombre")
    search_fields = ["nombre"]
    ordering = ["-id"]
    list_per_page = 10
    search_help_text = on_search(search_fields)


class ProductoAdmin(admin.ModelAdmin):
    list_display = ("id","vendedor",
                    "categoria", "nombre",
                    "descripcion", "precio",
                    "stock", "rutaImagen",
                    "estado", "fecha_publicacion")
    autocomplete_fields = ["categoria"]
    list_filter = ["categoria", "estado"]
    search_fields = ["nombre", "vendedor__username", "vendedor__email"]
    date_hierarchy = "fecha_publicacion"
    readonly_fields = ["fecha_publicacion"]
    ordering = ["-id"]
    list_per_page = 10
    search_help_text = on_search(search_fields)
    list_select_related = ["vendedor", "categoria"]
    
    def get_readonly_fields(self, request, obj=None):
        campos = super().get_readonly_fields(request, obj)

        if obj is not None:
            return [*campos, "vendedor"]

        return campos


class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ["nombre"]
    ordering = ["-id"]
    list_per_page = 10
    search_help_text = on_search(search_fields)
    

class EtiquetaProductoAdmin(admin.ModelAdmin):
    list_display = ("producto", "etiqueta")
    search_fields = ["producto__nombre", "etiqueta__nombre"]
    autocomplete_fields = ["producto", "etiqueta"]
    list_select_related = ["producto", "etiqueta"]
    ordering = ["-id"]
    list_per_page = 20
    search_help_text = on_search(search_fields)


class SolicitudAdmin(PermisoAdmin):
    permitir_eliminar = True
    
    list_display = ("producto", "comprador",
                    "cantidad", "fecha",
                    "estado")
    list_filter = ["estado"]
    search_fields = ["producto__nombre", "comprador__username"]
    ordering = ["-fecha", "-id"]
    date_hierarchy = "fecha"
    readonly_fields = [
        "producto",
        "comprador",
        "cantidad",
        "fecha"]
    search_help_text = on_search(search_fields)
    list_select_related = ["producto", "comprador"]
    

class MetodoPagoAdmin(admin.ModelAdmin):
    list_display = ("tipo", "proveedor", "estado")
    list_filter = ["tipo", "proveedor", "estado"]
    ordering = ["-id"]
    list_per_page = 10
    

class PasarelaPagoAdmin(PermisoAdmin):
    list_display = ("proveedor", "direccion_facturacion","estado")
    list_filter = ["proveedor", "estado"]
    search_fields = ["direccion_facturacion"]
    ordering = ["-id"]
    list_per_page = 20
    search_help_text = on_search(search_fields)
    exclude = ["token_pago"]
    

class CarritoCompraAdmin(PermisoAdmin):
    permitir_eliminar = True
    
    list_display = ("comprador", "fecha", "estado")
    list_filter = ["estado", "fecha"]
    search_fields = ["comprador__username"]
    date_hierarchy = "fecha"
    readonly_fields = ["fecha"]
    ordering = ["id"]
    list_per_page = 10
    search_help_text = on_search(search_fields)
    list_select_related = ["comprador"]
    

class DetalleCarritoAdmin(PermisoAdmin):
    list_display = ("carrito", "producto", "cantidad", "precio_unitario")
    search_fields = ["carrito__comprador__username", "producto__nombre"]
    ordering = ["-id"]
    list_per_page = 20
    search_help_text = on_search(search_fields)
    list_select_related = ["carrito", "producto"]
    

class OrdenCompraAdmin(PermisoAdmin):
    permitir_eliminar = True
    
    list_display = ("usuario", "metodo_pago", "orden_origen", "pasarela", "fecha", "estado", "total")
    list_filter = ["metodo_pago", "pasarela", "estado"]
    search_fields = ["usuario__username"]
    ordering = ["-id"]
    date_hierarchy = "fecha"
    readonly_fields = ["fecha"]
    list_per_page = 10
    search_help_text = on_search(search_fields)
    list_select_related = ["usuario", "metodo_pago", "orden_origen", "pasarela"]
    
    def has_delete_permission(self, request, obj=None):
        if not super().has_delete_permission(request, obj):
            return False

        if obj is None:
            return True

        return (
            obj.estado == OrdenCompra.Estado.PENDIENTE_PAGO
            and not obj.detalles.exists()
            and not obj.pagos.exists()
            and not obj.ordenes_pago.exists()
        )


class DetalleOrdenAdmin(PermisoAdmin):
    
    list_display = ("orden", "producto", "solicitud", "cantidad", "precio_unitario", "estado", "subtotal")
    list_filter = ["estado"]
    search_fields = ["producto__nombre", "orden__usuario__username"]
    search_help_text = on_search(search_fields)
    list_select_related = ["orden", "producto", "solicitud"]
    

class PagoAdmin(PermisoAdmin):
    list_display = ("orden", "monto", "fecha_pago", "estado")
    list_filter = ["estado"]
    search_fields = ["orden__usuario__username"]
    ordering = ["-id"]
    date_hierarchy = "fecha_pago"
    readonly_fields = ["fecha_pago"]
    search_help_text = on_search(search_fields)
    list_select_related = ["orden"]
    

class TransaccionPagoAdmin(PermisoAdmin):
    list_display = ("pasarela", "pago", "codigo_referencia", "fecha", "resultado", "estado")
    list_filter = ["pasarela", "estado"]
    search_fields = ["codigo_referencia", "pago__orden__usuario__username"]
    list_select_related = ["pasarela", "pago__orden__usuario"]
    ordering = ["-fecha", "-id"]
    list_per_page = 20
    date_hierarchy = "fecha"
    readonly_fields = ["fecha"]
    
    
admin.site.register(PerfilUsuario, PerfilUsuarioAdmin)
admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Etiqueta, EtiquetaAdmin)
admin.site.register(EtiquetaProducto, EtiquetaProductoAdmin)
admin.site.register(Solicitud, SolicitudAdmin)
admin.site.register(MetodoPago, MetodoPagoAdmin)
admin.site.register(CarritoCompra, CarritoCompraAdmin)
admin.site.register(DetalleCarrito, DetalleCarritoAdmin)
admin.site.register(OrdenCompra, OrdenCompraAdmin)
admin.site.register(DetalleOrden, DetalleOrdenAdmin)
admin.site.register(PasarelaPago, PasarelaPagoAdmin)
admin.site.register(Pago, PagoAdmin)
admin.site.register(TransaccionPago, TransaccionPagoAdmin)