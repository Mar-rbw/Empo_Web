| N°  | Bloque | La Aplicación debe                                                                                                         | Criterio |
| --- | ------ | -------------------------------------------------------------------------------------------------------------------------- | -------- |
| 1   | Datos  | Conectarse a una base de datos MySQL propia del proyecto                                                                   | 2.1.1    |
| 2   | Datos  | Tener modelos y migraciones de las cuatro entidades con todas sus relaciones, incluida la solicitud que une a dos usuarios | 2.1.1    |
| 3   | Datos  | Administrar las cuatro entidades desde el panel de administración, con listado, filtro y búsqueda configurados             | 2.1.2    |
## Entidades del caso
Son seis tablas:
* Los usuarios
* Las cuatro entidades de abajo y la tabla intermedia de las etiquetas.
  * Producto
  * Catálogo
  * Etiqueta
  * Solicitud

| Entidad                                 | Representa                                                                                                                                                                                                                | Datos sugeridos                                                                                                                               |     |     |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | --- | --- |
| Principal: Producto(Dueño: El vendedor) | Un producto a la venta                                                                                                                                                                                                    | Nombre, descripción, precio, stock, estado(activo, agotado), fecha de publicación.                                                            |     |     |
| Catálogo: Categoría de producto         | Alimentos, artesanía, ropa                                                                                                                                                                                                | Nombre                                                                                                                                        |     |     |
| Etiqueta: Eitqueta comercial            | Nuevo, Oferta, econlógico                                                                                                                                                                                                 | Nombre                                                                                                                                        |     |     |
| Solicitud: Pedido(lo crea el comprador) | Unidades pedidas de un producto                                                                                                                                                                                           | Producto, comprador, cantidad, fecha, estado(pendiente, aceptado, rechazado)                                                                  |     |     |
| Usuario                                 | Comprador o vendedor de productos                                                                                                                                                                                         | Nombre, Apellido, Rut, email, celular, dirección, Telefono fijo(Obligatorio en rol vendedor), Contraseña, Pais, Ciudad, region, Codigo postal |     |     |
| Etiqueta_Producto                       | Relación de N:M entre una etiqueta que puede tener muchos productos asignados como un producto tiene muchas etiquetas                                                                                                     |                                                                                                                                               |     |     |
| MetodoPago                              | Tipo de pago a realizar                                                                                                                                                                                                   | Tipo, proveedor, estado                                                                                                                       |     |     |
| PasarelaPago                            | Entidad simulada, encarga de gestionar los pagos                                                                                                                                                                          | Numero de la tarjeta, Nombre del titular, fecha de vencimiento, codigo de seguridad(CVV/CVC), Dirección de facturacción                       |     |     |
| Pago                                    | Monto a pagar a los respectivos vendedores                                                                                                                                                                                | monto, fecha_pago, Estado                                                                                                                     |     |     |
| CarritoCompras                          | Carrito de Compras que almacena el total de compras a realizar por el comprador                                                                                                                                           | fecha, estado                                                                                                                                 |     |     |
| DetalleCarrito                          | El detalle de los productos a comprar                                                                                                                                                                                     | Producto, Cantidad, Precio_unitario                                                                                                           |     |     |
| TransaccionPago                         | Entidad encargada de dar el resultado final de la transacción                                                                                                                                                             |                                                                                                                                               |     |     |
| OrdenCompra                             | Entidad encargada de guardar los productos finales a comprar y sumar los de solicitud aprovada para realizar el pago                                                                                                      |                                                                                                                                               |     |     |
| DetalleOrden                            | Entidad que enlista el producto y estado de solicitud. Si el producto fue cancelado no debe aparecer. Si el producto fue rechazado debe enlistarse, no debe descontar del stock del producto ni debe sumar al pago final. |                                                                                                                                               |     |     |
| CarritoCompra                           | entidad encarga de almacenar temporalmente las compras del cliente. Si pasa más de 48 horas debe cambiar el estado a abandonado. Deberá ser eliminada por un trigger diario.                                              | Fecha, estado                                                                                                                                 |     |     |
| DetalleCarrito                          | Entidad que enlista los productos interesados en ese momento. Al momento antes de generar la orden de compra. Se debe pasar por una fase de aprobación en solicitud.                                                      | Cantidad, PrecioUnitario                                                                                                                      |     |     |


| Elemento        | Decisión para el proyecto                                                                                                    |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Usuario y roles | Una cuenta puede ser comprador o vendedor, pero no ambos inicialmente. Se utilizará un campo `rol` con opciones controladas. |
| Contraseña      | Se utilizará el sistema de autenticación de Django, sin guardar contraseñas en texto plano.                                  |
| Categoría       | La categoría de un producto será opcional (`null=True`, `blank=True`).                                                       |
| Precio          | Se exigirá un valor mayor que cero.                                                                                          |
| Stock           | Será un entero mayor o igual que cero.                                                                                       |
| Etiquetas       | Cada producto podrá tener entre cero y cinco etiquetas.                                                                      |
| Solicitudes     | Se validarán propiedad del producto, stock, cantidad y duplicados pendientes.                                                |
| Órdenes         | Cada solicitud aprobada podrá asociarse a un detalle de orden;<br>Una orden podrá agrupar productos de distintos vendedores. |
| Pagos           | Se registrarán referencias y estados de transacción, evitando almacenar datos bancarios sensibles directamente.              |



```mermaid
---
title: Empo_DB_1
---
erDiagram

    USUARIO {
        int id_usuario PK
        string nombre
        string apellido
        string rut UK "Aplicar modulo 11"
        string email UK
        string celular
        string direccion
        string telefono_fijo
        string password
        string pais
        string ciudad
        string region
        string codigo_postal
        string rol
        string estado "Activo, Inactivo, Bloqueado, default=Activo"
    }

    CATEGORIA {
        int id_categoria PK
        string nombre
    }

    PRODUCTO {
        int id_producto PK
        int id_vendedor FK "Los vendedores no se pueden comprar a si mismos"
        int id_categoria FK "Es opcional, un registro puede quedar sin catalogo"
        string nombre
        text descripcion "Maximo de 500 caracteres"
        int precio "El precio debe ser mayor que cero"
        int stock "El stock no puede ser negativo, no puede superar el stock, no puede pedir productos, no puede pedir productos agotados"
        string rutaImagen
        string estado "Activo, Agotado, Inactivo. Si un producto recien ingresado es 0, default='Agotado', si stock es 0 cambia a agotado."
        datetime fecha_publicacion
    }

    ETIQUETA {
        int id_etiqueta PK "Si etiqueta no esta ligada a ningun producto, se elimina"
        string nombre "Maximo 5 registros por producto. "
    }

    ETIQUETA_PRODUCTO {
        int id_producto PK, FK
        int id_etiqueta PK, FK
    }

    SOLICITUD {
        int id_solicitud PK
        int id_producto FK
        int id_comprador FK "Comprador no puede tener dos pedidos pendientes del mismo producto ni pedir uno propio, no puede pedir productos agotados"
        int cantidad
        datetime fecha
        string estado "Pendiente, Aceptada, Rechazada, Cancelada (El vendedor acepta o rechaza los pedidos, el comprador solo puede cancelar los que siguen pendientes. default='Pendiente')"
    }

    METODO_PAGO {
        int id_metodo_pago PK
        string tipo
        string proveedor
        string estado "Activo, Inactivo(Default=Inactiva)"
    }

    PASARELA_PAGO {
        int id_pasarela PK
        string proveedor
        string direccion_facturacion
        string token_pago
        string estado "Operativa, Inactiva, Mantenimiento(Default=Operativa)"
    }

    CARRITO_COMPRA {
        int id_carrito PK
        int id_comprador FK
        datetime fecha
        string estado "Activo, Convertido, Abandonado(Default=Activo)"
    }

    DETALLE_CARRITO {
        int id_detalle_carrito PK
        int id_carrito FK
        int id_producto FK
        int cantidad
        int precio_unitario
    }

    ORDEN_COMPRA {
        int id_orden PK
        int id_usuario FK
        int id_metodo_pago FK
        int id_pasarela FK
        datetime fecha
        string estado "Pendiente_Pago, Procesando, Pagada, Cancelada, Reembolsada(Default='Pendiente_Pago')"
        int total "Monto total que debe pagar el cliente"
    }

    DETALLE_ORDEN {
        int id_detalle_orden PK
        int id_orden FK
        int id_producto FK
        int id_solicitud FK,UK
        int cantidad
        int precio_unitario
        string estado "Pendiente, Confirmado, Preparando, Enviado, Entregado, Cancelado, Reembolsado(default='Pendiente')"
        int subtotal
    }

    PAGO {
        int id_pago PK
        int id_orden FK
        int monto
        datetime fecha_pago
        string estado "Pendiente, Procesando, Aprobado, Rechazado, Cancelado, Reembolsado(default='Pendiente')"
    }

    TRANSACCION_PAGO {
        int id_transaccion PK
        int id_pasarela FK
        int id_pago FK
        string codigo_referencia
        datetime fecha
        string resultado
        string estado "Inciada, Procesando, Exitosa, Fallida, Cancelada(default='Iniciada')"
    }

        NOTIFICACION {
        int id_notificacion PK
        int id_usuario FK
        int id_solicitud FK
        string tipo "Solicitud aceptada, Solicitud rechazada, Stock insuficiente, Stock agotado, Pago aprobado, Pago rechazado"
        string mensaje
        boolean leida
        datetime fecha
    }

    COLA_COMPRA {
        int id_cola PK
        int id_usuario FK
        int id_producto FK
        int id_solicitud FK
        int cantidad_solicitada
        datetime fecha_ingreso
        datetime fecha_limite
        string estado "En_espera, Validando, Esperando_confirmación, Procesando_pago, Completada, Cancelada, Expirada"
    }

    RESERVA_STOCK {
        int id_reserva PK
        int id_cola FK
        int id_producto FK
        int cantidad
        datetime fecha_inicio
        datetime fecha_expiracion
        string estado "Activa, Consumida, Liberada, Expirada"
    }

    MOVIMIENTO_STOCK {
        int id_movimiento PK
        int id_producto FK
        int id_orden FK
        int cantidad
        int stock_anterior
        int stock_posterior
        string tipo "Entrada, Salida_venta, Ajuste, Reversion"
        datetime fecha
    }

    LOG_EVENTO {
        int id_log PK
        int id_usuario FK
        string entidad
        int id_registro
        string accion "Creación, Actualización, Eliminación, Cambio_estado, Error"
        string datos_anteriores
        string datos_nuevos
        datetime fecha
    }

    HISTORIAL_CARRITO {
        int id_historial PK
        int id_carrito FK
        string accion "Producto_agregado, Cantidad_modificada, Producto_eliminado, Convertido_orden"
        string detalle
        datetime fecha
    }

        

    USUARIO ||--o{ PRODUCTO : publica
    CATEGORIA ||--o{ PRODUCTO : clasifica
    PRODUCTO ||--o{ ETIQUETA_PRODUCTO : "tiene (1 : 0..5)"
    ETIQUETA ||--|{ ETIQUETA_PRODUCTO : "asignada (1: 1..N)"

    USUARIO ||--o{ SOLICITUD : crea
    PRODUCTO ||--o{ SOLICITUD : recibe

    USUARIO ||--o{ CARRITO_COMPRA : posee
    CARRITO_COMPRA ||--o{ DETALLE_CARRITO : contiene
    PRODUCTO ||--o{ DETALLE_CARRITO : incluido

    USUARIO ||--o{ ORDEN_COMPRA : realiza
    METODO_PAGO ||--o{ ORDEN_COMPRA : utiliza
    PASARELA_PAGO ||--o{ ORDEN_COMPRA : procesa

    ORDEN_COMPRA ||--o{ DETALLE_ORDEN : contiene
    PRODUCTO ||--o{ DETALLE_ORDEN : corresponde
    SOLICITUD ||--o| DETALLE_ORDEN : aprobada_o_rechazada

    ORDEN_COMPRA ||--o{ PAGO : genera
    PAGO ||--o{ TRANSACCION_PAGO : registra

    USUARIO ||--o{ NOTIFICACION : recibe
    SOLICITUD ||--o{ NOTIFICACION : genera

    USUARIO ||--o{ COLA_COMPRA : participa
    PRODUCTO ||--o{ COLA_COMPRA : requiere
    SOLICITUD ||--o{ COLA_COMPRA : autoriza

    COLA_COMPRA ||--o| RESERVA_STOCK : obtiene
    PRODUCTO ||--o{ RESERVA_STOCK : reserva

    PRODUCTO ||--o{ MOVIMIENTO_STOCK : registra
    ORDEN_COMPRA |o--o{ MOVIMIENTO_STOCK : origina

    USUARIO |o--o{ LOG_EVENTO : ejecuta
    CARRITO_COMPRA ||--o{ HISTORIAL_CARRITO : registra
```


En Django puedes implementar constraints (restricciones) y triggers (disparadores) directamente sobre la base de datos, aunque se hacen de maneras distintas.

Constraints: se definen normalmente en Meta.constraints dentro de tus modelos. Sirven para garantizar reglas como valores únicos, rangos válidos o combinaciones únicas de columnas.

Triggers: se crean normalmente mediante migraciones SQL, porque Django ORM no tiene una API integrada y general para definir triggers de base de datos.

1. Constraints en Django
Supongamos que tienes un modelo Producto y quieres asegurar que el precio no sea negativo y que el SKU sea único.


python
from django.db import models
from django.db.models import Q


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    sku = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)

    class Meta:
        constraints = [
            # El SKU debe ser único
            models.UniqueConstraint(
                fields=["sku"],
                name="uq_producto_sku",
            ),

            # El precio debe ser mayor o igual a cero
            models.CheckConstraint(
                condition=Q(precio__gte=0),
                name="ck_producto_precio_no_negativo",
            ),

            # El stock no puede ser negativo
            models.CheckConstraint(
                condition=Q(stock__gte=0),
                name="ck_producto_stock_no_negativo",
            ),
        ]
Después ejecutas:


bash
python manage.py makemigrations
python manage.py migrate
Django generará las migraciones para crear esas restricciones en la base de datos.

Importante: estas restricciones se aplican en la base de datos, por lo que también protegen ante operaciones realizadas fuera del ORM. No obstante, full_clean() no se ejecuta automáticamente al llamar a save(), y una violación de constraint puede generar una excepción IntegrityError.

Ejemplos de constraints habituales
Restricción

Uso

UniqueConstraint

Evitar duplicados

CheckConstraint

Validar condiciones sobre columnas

UniqueConstraint con varias columnas

Evitar combinaciones repetidas

UniqueConstraint(condition=...)

Unicidad condicional, si la base de datos la admite

Por ejemplo, para que un usuario no pueda tener dos registros activos del mismo tipo:


python
class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=["usuario", "tipo"],
            condition=Q(activo=True),
            name="uq_usuario_tipo_activo",
        ),
    ]
