```mermaid
---
title: Empo_DB_1
---
erDiagram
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
    }

    PERFIL_USUARIO {
        int id_perfil PK
        int id_usuario FK,UK
        string rut UK
        string celular
        string direccion
        string telefono_fijo
        string pais
        string ciudad
        string region
        string codigo_postal
        string rol "Comprador, Vendedor (default=Comprador)"
        string estado "Activo, Inactivo, Bloqueado (default=Activo)"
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
        int id_orden_origen FK "Opcional; identifica la orden inicial"
        datetime fecha
        string estado "Pendiente_Aprobacion, Pendiente_Pago, Procesando, Pagada, Cancelada, Reembolsada(Default='Pendiente_Pago')"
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

    AUTH_USER ||--o{ PRODUCTO : publica
    CATEGORIA ||--o{ PRODUCTO : clasifica
    PRODUCTO ||--o{ ETIQUETA_PRODUCTO : "tiene (1 : 0..5)"
    ETIQUETA ||--|{ ETIQUETA_PRODUCTO : "asignada (1: 1..N)"

    AUTH_USER ||--o{ SOLICITUD : crea
    PRODUCTO ||--o{ SOLICITUD : recibe

    AUTH_USER ||--o{ CARRITO_COMPRA : posee
    CARRITO_COMPRA ||--o{ DETALLE_CARRITO : contiene
    PRODUCTO ||--o{ DETALLE_CARRITO : incluido

    AUTH_USER ||--o{ ORDEN_COMPRA : realiza
    METODO_PAGO ||--o{ ORDEN_COMPRA : utiliza
    PASARELA_PAGO ||--o{ ORDEN_COMPRA : procesa
    ORDEN_COMPRA |o--o{ ORDEN_COMPRA : genera_orden_pago


    ORDEN_COMPRA ||--o{ DETALLE_ORDEN : contiene
    PRODUCTO ||--o{ DETALLE_ORDEN : corresponde
    SOLICITUD ||--o| DETALLE_ORDEN : aprobada_o_rechazada

    ORDEN_COMPRA ||--o{ PAGO : genera
    PAGO ||--o{ TRANSACCION_PAGO : registra

    AUTH_USER ||--o| PERFIL_USUARIO : tiene
```





erDiagram
    ORDEN_COMPRA {
        int id_orden PK
        int id_usuario FK
        
        int id_metodo_pago FK "Opcional hasta el pago"
        int id_pasarela FK "Opcional hasta el pago"
        datetime fecha
        string estado "Pendiente_Aprobacion, Pendiente_Pago, Procesando, Pagada, Cancelada, Reembolsada"
        int total
    }

    DETALLE_ORDEN {
        int id_detalle_orden PK
        int id_orden FK
        int id_producto FK
        int id_solicitud FK,UK
        int cantidad
        int precio_unitario
        string estado "Pendiente, Confirmado, Preparando, Enviado, Entregado, Cancelado, Reembolsado"
        int subtotal
    }

    SOLICITUD {
        int id_solicitud PK
        int id_producto FK
        int id_comprador FK
        int cantidad
        datetime fecha
        string estado "Pendiente, Aceptada, Rechazada, Cancelada"
    }

    
