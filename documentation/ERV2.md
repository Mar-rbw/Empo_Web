```mermaid
---
title: Empo_DB_2
---
erDiagram

    USUARIO {
        int id_usuario PK
        string nombre
        string apellido
        string rut UK "Validar modulo 11"
        string email UK
        string celular
        string direccion
        string telefono_fijo "Obligatorio para vendedores"
        string password "Hash seguro"
        string pais
        string ciudad
        string region
        string codigo_postal
        string rol "Comprador, Vendedor"
        string estado "Activo, Inactivo, Bloqueado. Default Activo"
    }

    CATEGORIA {
        int id_categoria PK
        string nombre UK
    }

    PRODUCTO {
        int id_producto PK
        int id_vendedor FK
        int id_categoria FK "Opcional"
        string nombre
        text descripcion "Maximo 500 caracteres"
        int precio "Mayor que cero"
        int stock "Mayor o igual a cero"
        string rutaImagen
        string estado "Activo, Agotado, Inactivo"
        datetime fecha_publicacion
    }

    ETIQUETA {
        int id_etiqueta PK
        string nombre UK "Eliminar si queda sin productos"
    }

    ETIQUETA_PRODUCTO {
        int id_producto PK,FK
        int id_etiqueta PK,FK
    }

    SOLICITUD {
        int id_solicitud PK
        int id_producto FK
        int id_comprador FK
        int cantidad "Mayor que cero"
        datetime fecha
        string estado "Pendiente, Aceptada, Rechazada, Cancelada. Default Pendiente"
    }

    METODO_PAGO {
        int id_metodo_pago PK
        string tipo
        string proveedor
        string estado "Activo, Inactivo. Default Inactivo"
    }

    PASARELA_PAGO {
        int id_pasarela PK
        string proveedor
        string estado "Operativa, Inactiva, Mantenimiento. Default Operativa"
    }

    CARRITO_COMPRA {
        int id_carrito PK
        int id_comprador FK
        datetime fecha
        string estado "Activo, Convertido, Abandonado. Default Activo"
    }

    DETALLE_CARRITO {
        int id_detalle_carrito PK
        int id_carrito FK
        int id_producto FK
        int id_solicitud FK,UK "Requiere solicitud aceptada"
        int cantidad "No superar cantidad autorizada"
        int precio_unitario
    }

    ORDEN_COMPRA {
        int id_orden PK
        int id_usuario FK
        int id_carrito FK "Carrito de origen"
        int id_metodo_pago FK
        int id_pasarela FK
        datetime fecha
        string estado "Pendiente_Pago, Procesando, Pagada, Cancelada, Reembolsada"
        int total "Suma de subtotales"
    }

    DETALLE_ORDEN {
        int id_detalle_orden PK
        int id_orden FK
        int id_producto FK
        int id_solicitud FK,UK "Solicitud aceptada obligatoria"
        int cantidad
        int precio_unitario
        string estado "Pendiente, Confirmado, Preparando, Enviado, Entregado, Cancelado, Reembolsado"
        int subtotal "Cantidad por precio_unitario"
    }

    PAGO {
        int id_pago PK
        int id_orden FK
        int monto
        datetime fecha_pago
        string estado "Pendiente, Procesando, Aprobado, Rechazado, Cancelado, Reembolsado"
    }

    TRANSACCION_PAGO {
        int id_transaccion PK
        int id_pasarela FK
        int id_pago FK
        string codigo_referencia UK
        string token_pago "Referencia simulada no sensible"
        datetime fecha
        string resultado
        string estado "Iniciada, Procesando, Exitosa, Fallida, Cancelada"
    }

    NOTIFICACION {
        int id_notificacion PK
        int id_usuario FK
        int id_solicitud FK "Opcional"
        int id_orden FK "Opcional"
        string tipo "Solicitud aceptada o rechazada, Stock, Pago"
        string mensaje
        boolean leida "Default false"
        datetime fecha
    }

    COLA_COMPRA {
        int id_cola PK
        int id_usuario FK
        int id_producto FK
        int id_solicitud FK
        int id_orden FK "Opcional durante checkout"
        int cantidad_solicitada
        int cantidad_confirmada "Opcional si acepta menos"
        datetime fecha_ingreso
        datetime fecha_limite "Maximo 5 minutos para confirmar"
        string estado "En_espera, Validando, Esperando_confirmacion, Procesando_pago, Completada, Cancelada, Expirada"
    }

    RESERVA_STOCK {
        int id_reserva PK
        int id_cola FK
        int id_producto FK
        int cantidad "Mayor que cero"
        datetime fecha_inicio
        datetime fecha_expiracion
        string estado "Activa, Consumida, Liberada, Expirada"
    }

    MOVIMIENTO_STOCK {
        int id_movimiento PK
        int id_producto FK
        int id_orden FK "Opcional para ajustes manuales"
        int cantidad
        int stock_anterior
        int stock_posterior
        string tipo "Entrada, Salida_venta, Ajuste, Reversion"
        datetime fecha
    }

    LOG_EVENTO {
        int id_log PK
        int id_usuario FK "Opcional para eventos automaticos"
        string id_correlacion "Agrupa eventos de un proceso"
        string entidad
        int id_registro
        string accion "Creacion, Actualizacion, Eliminacion, Cambio_estado, Error"
        text datos_anteriores "Sin datos sensibles"
        text datos_nuevos "Sin datos sensibles"
        datetime fecha
    }

    HISTORIAL_CARRITO {
        int id_historial PK
        int id_carrito FK
        string accion "Producto_agregado, Cantidad_modificada, Producto_eliminado, Convertido_orden"
        text detalle
        datetime fecha
    }

    %% USUARIOS Y CATALOGO

    USUARIO ||--o{ PRODUCTO : publica
    CATEGORIA |o--o{ PRODUCTO : clasifica

    PRODUCTO ||--o{ ETIQUETA_PRODUCTO : "maximo 5 etiquetas"
    ETIQUETA ||--|{ ETIQUETA_PRODUCTO : "minimo 1 producto"

    %% SOLICITUDES

    USUARIO ||--o{ SOLICITUD : crea
    PRODUCTO ||--o{ SOLICITUD : recibe

    %% CARRITO

    USUARIO ||--o{ CARRITO_COMPRA : posee
    CARRITO_COMPRA ||--o{ DETALLE_CARRITO : contiene
    PRODUCTO ||--o{ DETALLE_CARRITO : incluido
    SOLICITUD ||--o| DETALLE_CARRITO : habilita

    %% ORDENES

    USUARIO ||--o{ ORDEN_COMPRA : realiza
    CARRITO_COMPRA ||--o| ORDEN_COMPRA : genera
    METODO_PAGO ||--o{ ORDEN_COMPRA : utiliza
    PASARELA_PAGO ||--o{ ORDEN_COMPRA : selecciona

    ORDEN_COMPRA ||--|{ DETALLE_ORDEN : contiene
    PRODUCTO ||--o{ DETALLE_ORDEN : corresponde
    SOLICITUD ||--o| DETALLE_ORDEN : origina_compra

    %% PAGOS

    ORDEN_COMPRA ||--o{ PAGO : genera
    PAGO ||--o{ TRANSACCION_PAGO : registra
    PASARELA_PAGO ||--o{ TRANSACCION_PAGO : procesa

    %% NOTIFICACIONES

    USUARIO ||--o{ NOTIFICACION : recibe
    SOLICITUD |o--o{ NOTIFICACION : genera
    ORDEN_COMPRA |o--o{ NOTIFICACION : genera

    %% COLA DE COMPRA

    USUARIO ||--o{ COLA_COMPRA : participa
    PRODUCTO ||--o{ COLA_COMPRA : requiere
    SOLICITUD ||--o{ COLA_COMPRA : autoriza
    ORDEN_COMPRA |o--o{ COLA_COMPRA : agrupa

    %% RESERVAS TEMPORALES

    COLA_COMPRA ||--o{ RESERVA_STOCK : obtiene
    PRODUCTO ||--o{ RESERVA_STOCK : reserva

    %% MOVIMIENTOS DE INVENTARIO

    PRODUCTO ||--o{ MOVIMIENTO_STOCK : registra
    ORDEN_COMPRA |o--o{ MOVIMIENTO_STOCK : origina

    %% AUDITORIA E HISTORIAL

    USUARIO |o--o{ LOG_EVENTO : ejecuta
    CARRITO_COMPRA ||--o{ HISTORIAL_CARRITO : registra
```