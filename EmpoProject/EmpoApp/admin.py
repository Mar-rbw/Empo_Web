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

# Mejorar
""""
list_filter
Search_filter
ordering
readonly_fields
list_per_page
autocomplete_fields
Usar relaciones para describir mejor ejemplo vendedor_email
site_header
site_title
index_title 
exclude
TabularInline
inlines

"""


class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ("usuario", "rut", "celular", "direccion", "telefono_fijo", "pais", "ciudad", "region", "codigo_postal", "rol", "estado", "rutaImagen")
    

class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)


class ProductoAdmin(admin.ModelAdmin):
    list_display = ("vendedor", "categoria", "nombre", "descripcion", "precio", "stock", "rutaImagen", "estado", "fecha_publicacion")


class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    

class EtiquetaProductoAdmin(admin.ModelAdmin):
    list_display = ("producto", "etiqueta")


class SolicitudAdmin(admin.ModelAdmin):
    list_display = ("producto", "comprador", "cantidad", "fecha", "estado")
    

class MetodoPagoAdmin(admin.ModelAdmin):
    list_display = ("tipo", "proveedor", "estado")
    

class PasarelaPagoAdmin(admin.ModelAdmin):
    list_display = ("proveedor", "direccion_facturacion", "token_pago", "estado")
    

class CarritoCompraAdmin(admin.ModelAdmin):
    list_display = ("comprador", "fecha", "estado")
    

class DetalleCarritoAdmin(admin.ModelAdmin):
    list_display = ("carrito", "producto", "cantidad", "precio_unitario")
    

class OrdenCompraAdmin(admin.ModelAdmin):
    list_display = ("usuario", "metodo_pago", "orden_origen", "pasarela", "fecha", "estado", "total")


class DetalleOrdenAdmin(admin.ModelAdmin):
    list_display = ("orden", "producto", "solicitud", "cantidad", "precio_unitario", "estado", "subtotal")
    

class PagoAdmin(admin.ModelAdmin):
    list_display = ("orden", "monto", "fecha_pago", "estado")
    

class TransaccionPagoAdmin(admin.ModelAdmin):
    list_display = ("pasarela", "pago", "codigo_referencia", "fecha", "resultado", "estado")
    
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