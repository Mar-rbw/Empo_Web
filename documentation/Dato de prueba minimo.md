# Datos de prueba mínimos para Empo_DB_1 en MySQL

Estos son los registros de prueba que necesitas para poblar las tablas de tu proyecto, no la creación de la base de datos ni las tablas. Los datos están pensados para probar el catálogo, los roles, los productos, las etiquetas, el carrito, las solicitudes, las órdenes y los pagos.

Los prepararé como datos ficticios compatibles con el modelo entidad-relación que compartiste, utilizando identificadores explícitos para facilitar la ejecución de los casos de prueba CP-001 a CP-065.

## 1. Usuarios de prueba

Se necesitan dos vendedores y dos compradores para probar compras entre distintos vendedores, permisos y solicitudes propias o ajenas.

|id_usuario|nombre|apellido|rut|email|rol|
|---|---|---|---|---|---|
|1|Ana|Torres|11111111-1|ana.vendedora@test.cl|vendedor|
|2|Luis|Muñoz|22222222-2|luis.vendedor@test.cl|vendedor|
|3|Camila|Soto|33333333-3|camila.compradora@test.cl|comprador|
|4|Pedro|Rojas|44444444-4|pedro.comprador@test.cl|comprador|

Para los demás campos de `USUARIO`, utiliza datos ficticios como estos:

- País: Chile.
    
- Región: Metropolitana.
    
- Ciudad: Santiago.
    
- Dirección: `Calle de prueba 100`.
    
- Celular: números ficticios reservados para el entorno de pruebas.
    
- Contraseña: cuentas creadas mediante el sistema de autenticación de Django, no mediante contraseñas en texto plano insertadas directamente en MySQL.
    

Importante: si utilizas el modelo de usuario de Django, debes crear las cuentas con Django y asociar estos perfiles a sus identificadores reales. No insertes contraseñas directamente en la columna `password`.

## 2. Categorías

Inserta tres categorías para probar listados, filtros y productos sin categoría.

sql

```
INSERT INTO CATEGORIA (id_categoria, nombre) VALUES
(1, 'Artesanía'),
(2, 'Decoración'),
(3, 'Accesorios');
```

## 3. Etiquetas

Seis etiquetas permiten probar productos con cero, dos, cinco y seis etiquetas.

sql

```
INSERT INTO ETIQUETA (id_etiqueta, nombre) VALUES
(1, 'artesanal'),
(2, 'reciclado'),
(3, 'decorativo'),
(4, 'regalo'),
(5, 'local'),
(6, 'hecho-a-mano');
```

## 4. Productos

Estos seis productos cubren las pruebas de productos recientes, categorías opcionales, stock agotado, productos inactivos, precios y etiquetas.

|ID|Vendedor|Categoría|Producto|Precio|Stock|Estado|
|---|---|---|---|---|---|---|
|1|Ana (1)|Artesanía (1)|Cuaderno artesanal|5000|10|activo|
|2|Ana (1)|Decoración (2)|Vela decorativa|4500|20|activo|
|3|Luis (2)|Accesorios (3)|Pulsera tejida|3000|5|activo|
|4|Luis (2)|Sin categoría|Llavero reciclado|2000|8|activo|
|5|Ana (1)|Decoración (2)|Florero artesanal|8000|0|activo|
|6|Luis (2)|Artesanía (1)|Adorno de madera|6500|12|inactivo|

sql

```
INSERT INTO PRODUCTO
(id_producto, `id_usuario(vendedor)`, id_categoria, nombre,
 descripcion, precio, stock, estado, fecha_publicacion)
VALUES
(1, 1, 1, 'Cuaderno artesanal',
 'Cuaderno elaborado a mano.', 5000, 10, 'activo',
 '2026-10-15 10:00:00'),
(2, 1, 2, 'Vela decorativa',
 'Vela artesanal para decoración.', 4500, 20, 'activo',
 '2026-10-16 10:00:00'),
(3, 2, 3, 'Pulsera tejida',
 'Pulsera hecha a mano.', 3000, 5, 'activo',
 '2026-10-17 10:00:00'),
(4, 2, NULL, 'Llavero reciclado',
 'Llavero fabricado con materiales reutilizados.', 2000, 8, 'activo',
 '2026-10-18 10:00:00'),
(5, 1, 2, 'Florero artesanal',
 'Florero decorativo sin unidades disponibles.', 8000, 0, 'activo',
 '2026-10-19 10:00:00'),
(6, 2, 1, 'Adorno de madera',
 'Adorno temporalmente desactivado.', 6500, 12, 'inactivo',
 '2026-10-20 10:00:00');
```

Con estos registros puedes verificar que la portada muestre los cuatro productos más recientes, que el llavero no tenga categoría y que los productos agotados o inactivos no admitan nuevas solicitudes.

## 5. Relación entre productos y etiquetas

sql

```
INSERT INTO ETIQUETA_PRODUCTO (id_producto, id_etiqueta) VALUES
(1, 1),
(1, 4),
(2, 1),
(2, 3),
(2, 4),
(2, 5),
(2, 6),
(3, 1),
(3, 5),
(4, 2),
(4, 6),
(6, 1),
(6, 2),
(6, 3),
(6, 4),
(6, 5),
(6, 6);
```

El producto 2 tiene exactamente cinco etiquetas y el producto 6 tiene seis para probar la validación del límite. La fila que asigna la sexta etiqueta al producto 6 debe utilizarse únicamente como prueba negativa, no como estado válido de los datos iniciales. Para mantener la base de datos en un estado válido, ejecuta primero las asignaciones permitidas y luego prueba la sexta etiqueta por separado.

## 6. Solicitudes de compra

Utiliza estas cuatro solicitudes para comprobar los distintos estados.

|ID|Producto|Comprador|Cantidad|Estado|
|---|---|---|---|---|
|1|Cuaderno artesanal|Camila (3)|2|pendiente|
|2|Pulsera tejida|Pedro (4)|1|aceptado|
|3|Vela decorativa|Camila (3)|2|rechazado|
|4|Llavero reciclado|Pedro (4)|1|cancelado|

sql

```
INSERT INTO SOLICITUD
(id_solicitud, id_producto, id_comprador, cantidad, fecha, estado)
VALUES
(1, 1, 3, 2, '2026-10-20 09:00:00', 'pendiente'),
(2, 3, 4, 1, '2026-10-20 09:15:00', 'aceptado'),
(3, 2, 3, 2, '2026-10-20 09:30:00', 'rechazado'),
(4, 4, 4, 1, '2026-10-20 09:45:00', 'cancelado');
```

Estos registros son ejemplos para probar la consulta de solicitudes y los cambios de estado. Si tu implementación reserva stock al crear una solicitud pendiente, los valores iniciales de inventario deben ajustarse para reflejar las reservas, o bien debes crear las solicitudes mediante la aplicación.

## 7. Métodos de pago y pasarela

sql

```
INSERT INTO METODO_PAGO
(id_metodo_pago, tipo, proveedor, estado)
VALUES
(1, 'tarjeta', 'Proveedor de prueba', 'activo'),
(2, 'transferencia', 'Proveedor de prueba', 'activo');

INSERT INTO PASARELA_PAGO
(id_pasarela, proveedor, direccion_facturacion, token_pago)
VALUES
(1, 'Pasarela Sandbox', 'Dirección ficticia 100, Santiago',
 'TOKEN_FICTICIO_NO_VALIDO');
```

El token es un valor ficticio para pruebas de estructura. No permite procesar pagos reales.

## 8. Carritos y detalles

sql

```
INSERT INTO CARRITO_COMPRA
(id_carrito, id_comprador, fecha, estado)
VALUES
(1, 3, '2026-10-20 10:00:00', 'activo'),
(2, 4, '2026-10-20 10:05:00', 'activo');

INSERT INTO DETALLE_CARRITO
(id_detalle_carrito, id_carrito, id_producto, cantidad, precio_unitario)
VALUES
(1, 1, 1, 2, 5000),
(2, 1, 3, 1, 3000),
(3, 2, 2, 1, 4500);
```

El carrito de Camila contiene productos de Ana y Luis, lo que permite probar la compra a varios vendedores.

## 9. Órdenes y detalles

sql

```
INSERT INTO ORDEN_COMPRA
(id_orden, id_usuario, id_metodo_pago, id_pasarela,
 fecha, estado, total)
VALUES
(1, 3, 1, 1, '2026-10-20 10:30:00', 'pendiente', 13000),
(2, 4, 2, 1, '2026-10-20 10:45:00', 'pagada', 4500);

INSERT INTO DETALLE_ORDEN
(id_detalle_orden, id_orden, id_producto, id_solicitud,
 cantidad, precio_unitario, estado, subtotal)
VALUES
(1, 1, 1, 1, 2, 5000, 'pendiente', 10000),
(2, 1, 3, NULL, 1, 3000, 'pendiente', 3000),
(3, 2, 2, NULL, 1, 4500, 'aceptado', 4500);
```

En este ejemplo, la primera orden suma $13.000 y contiene productos de dos vendedores. Los detalles con `id_solicitud = NULL` son apropiados solo si esa columna admite valores nulos y tu flujo permite líneas de orden que todavía no están vinculadas a una solicitud.

## 10. Pagos y transacciones

sql

```
INSERT INTO PAGO
(id_pago, id_orden, id_vendedor, monto, fecha_pago, estado)
VALUES
(1, 1, 1, 10000, '2026-10-20 10:31:00', 'pendiente'),
(2, 1, 2, 3000, '2026-10-20 10:31:00', 'pendiente'),
(3, 2, 1, 4500, '2026-10-20 10:46:00', 'aprobado');

INSERT INTO TRANSACCION_PAGO
(id_transaccion, id_pago, codigo_referencia, fecha, resultado, estado)
VALUES
(1, 1, 'TEST-TRANS-001', '2026-10-20 10:31:00',
 'En espera', 'pendiente'),
(2, 2, 'TEST-TRANS-002', '2026-10-20 10:31:00',
 'En espera', 'pendiente'),
(3, 3, 'TEST-TRANS-003', '2026-10-20 10:46:00',
 'Aprobado en sandbox', 'aprobado');
```

Estos estados son ilustrativos. Ajusta los nombres (`pendiente`, `pagada`, `aprobado`, etc.) a las opciones exactas que utilices en tus modelos Django.

## 11. Orden recomendado de inserción

Ejecuta los `INSERT` respetando las claves foráneas:

1. `USUARIO` — preferiblemente mediante Django si utilizas su autenticación.
    
2. `CATEGORIA`.
    
3. `ETIQUETA`.
    
4. `PRODUCTO`.
    
5. `ETIQUETA_PRODUCTO`.
    
6. `SOLICITUD`.
    
7. `METODO_PAGO` y `PASARELA_PAGO`.
    
8. `CARRITO_COMPRA`.
    
9. `DETALLE_CARRITO`.
    
10. `ORDEN_COMPRA`.
    
11. `DETALLE_ORDEN`.
    
12. `PAGO`.
    
13. `TRANSACCION_PAGO`.
    

Importante: este conjunto es una base de datos de prueba ilustrativa, no un estado de negocio completamente conciliado. Antes de utilizarlo para validar inventario y pagos, asegúrate de que las cantidades reservadas, los estados de las solicitudes y los totales de las órdenes sean consistentes con la lógica implementada.