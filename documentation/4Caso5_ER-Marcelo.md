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

| Entidad                                 | Representa                                                                                                            | Datos sugeridos                                                                                                                               |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Principal: Producto(Dueño: El vendedor) | Un producto a la venta                                                                                                | Nombre, descripción, precio, stock, estado(activo, agotado), fecha de publicación.                                                            |
| Catálogo: Categoría de producto         | Alimentos, artesanía, ropa                                                                                            | Nombre                                                                                                                                        |
| Etiqueta: Eitqueta comercial            | Nuevo, Oferta, econlógico                                                                                             | Nombre                                                                                                                                        |
| Solicitud: Pedido(lo crea el comprador) | Unidades pedidas de un producto                                                                                       | Producto, comprador, cantidad, fecha, estado(pendiente, aceptado, rechazado)                                                                  |
| Usuario                                 | Comprador o vendedor de productos                                                                                     | Nombre, Apellido, Rut, email, celular, dirección, Telefono fijo(Obligatorio en rol vendedor), Contraseña, Pais, Ciudad, region, Codigo postal |
| Etiqueta_Producto                       | Relación de N:M entre una etiqueta que puede tener muchos productos asignados como un producto tiene muchas etiquetas |                                                                                                                                               |
| MetodoPago                              |                                                                                                                       | Tipo, proveedor, estado                                                                                                                       |
| PasarelaPago                            | Entidad simulada, encarga de gestionar los pagos                                                                      | Numero de la tarjeta, Nombre del titular, fecha de vencimiento, codigo de seguridad(CVV/CVC), Dirección de facturacción                       |
| Pago                                    |                                                                                                                       | monto, fecha_pago, Estado                                                                                                                     |
| CarritoCompras                          | Carrito de Compras que almacena el total de compras a realizar por el comprador                                       | fecha, estado                                                                                                                                 |
| DetalleCarrito                          | El detalle de los productos a comprar                                                                                 | Producto, Cantidad, Precio_unitario                                                                                                           |
| Pedido                                  |                                                                                                                       |                                                                                                                                               |
| OrdenCompra                             |                                                                                                                       |                                                                                                                                               |

# Tabla Producto


| Entidad  | Relación | Conexión          | Cardinalidad |
| -------- | --------- | ----------------- | ------------ |
| Producto | asignado  | Catalogo          | 1..N         |
|          | asignado  | Etiqueta          | N..M         |
|          | asociado  | Solicitud         | 1..N         |
|          |           | Usuario           |              |
|          |           | Etiqueta_producto |              |
|          |           | metodoPago        |              |
|          |           | PasarelaPago      |              |
|          |           | Pago              |              |
|          |           | CarritoCompras    |              |
|          |           | DetalleCarrito    |              |
Un producto puede estar asignado a muchas categorias(si el producto )
# Tabla Catalogo

| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| Catalogo       |           | Producto          |              |
|                |           | Etiqueta          |              |
|                |           | Solicitud         |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | metodoPago        |              |
|                |           | PasarelaPago      |              |
|                |           | Pago              |              |
|                |           | CarritoCompras    |              |
|                |           | DetalleCarrito    |              |
# Tabla Etiqueta

| Entidad  | Relación | Conexión | Cardinalidad |
| -------- | --------- | -------- | ------------ |
| Etiqueta |           | Producto |              |
|          |           | Producto |              |
|          |           |          |              |
|          |           |          |              |
|          |           |          |              |
|          |           |          |              |
|          |           |          |              |
|          |           |          |              |
|          |           |          |              |
|          |           |          |              |

# Tabla Solicitud

| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| Solicitud      |           | Catalogo          |              |
|                |           | Etiqueta          |              |
|                |           | Producto          |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | metodoPago        |              |
|                |           | PasarelaPago      |              |
|                |           | Pago              |              |
|                |           | CarritoCompras    |              |
|                |           | DetalleCarrito    |              |
# Tabla Usuario

| Entidad | Relación | Conexión          | Cardinalidad |
| ------- | --------- | ----------------- | ------------ |
| Usuario |           | Catalogo          |              |
|         |           | Etiqueta          |              |
|         |           | Solicitud         |              |
|         |           | Producto          |              |
|         |           | Etiqueta_producto |              |
|         |           | metodoPago        |              |
|         |           | PasarelaPago      |              |
|         |           | Pago              |              |
|         |           | CarritoCompras    |              |
|         |           |                   |              |
# Tabla MetodoPago

| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| MetodoPago     |           | Catalogo          |              |
|                |           | Etiqueta          |              |
|                |           | Solicitud         |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | Producto          |              |
|                |           | PasarelaPago      |              |
|                |           | Pago              |              |
|                |           | CarritoCompras    |              |
|                |           | DetalleCarrito    |              |

# Tabla PasarelaPago

| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| PasarelaPago   |           | Catalogo          |              |
|                |           | Etiqueta          |              |
|                |           | Solicitud         |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | metodoPago        |              |
|                |           | Producto          |              |
|                |           | Pago              |              |
|                |           | CarritoCompras    |              |
|                |           | DetalleCarrito    |              |
# Tabla Pago
| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| Pago           |           | Catalogo          |              |
|                |           | Etiqueta          |              |
|                |           | Solicitud         |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | metodoPago        |              |
|                |           | PasarelaPago      |              |
|                |           | Producto          |              |
|                |           | CarritoCompras    |              |
|                |           | DetalleCarrito    |              |

# Tabla CarritoCompras

| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| CarritoCompras |           | Catalogo          |              |
|                |           | Etiqueta          |              |
|                |           | Solicitud         |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | metodoPago        |              |
|                |           | PasarelaPago      |              |
|                |           | Pago              |              |
|                |           | Producto          |              |
|                |           | DetalleCarrito    |              |

# Tabla DetalleCarrito

| Entidad        | Relación | Conexión          | Cardinalidad |
| -------------- | --------- | ----------------- | ------------ |
| DetalleCarrito |           | Catalogo          |              |
|                |           | Etiqueta          |              |
|                |           | Solicitud         |              |
|                |           | Usuario           |              |
|                |           | Etiqueta_producto |              |
|                |           | metodoPago        |              |
|                |           | PasarelaPago      |              |
|                |           | Pago              |              |
|                |           | CarritoCompras    |              |
|                |           | Producto          |              |



```mermaid
---
title: Empo_DB_V1
---

erDiagram


    CUSTOMER ||--o{ ORDER : places

    ORDER ||--|{ ORDER_ITEM : contains

    PRODUCT ||--o{ ORDER_ITEM : includes

    CUSTOMER {

        string id

        string name

        string email

    }

    ORDER {

        string id

        date orderDate

        string status

    }

    PRODUCT {

        string id

        string name

        float price

    }

    ORDER_ITEM {

        int quantity

        float price

    }
```

