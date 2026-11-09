-- EMPO: datos ficticios de prueba para MySQL 8.0.16+ (tablas InnoDB).
-- Fuente: modelos de Markdown pegado(1).md proporcionados el 2026-11-09.
-- USO: ejecutar primero python manage.py migrate. Seleccionar la BD de pruebas.
-- CLI: mysql --default-character-set=utf8mb4 -u TU_USUARIO -p TU_BD < empo_datos_prueba_10.sql
-- Workbench: abrir este archivo, seleccionar el esquema y ejecutar TODO el script.
-- Requiere CREATE ROUTINE y EXECUTE para el procedimiento temporal de carga.
-- Crea 10 filas en CADA una de las 15 tablas de datos indicadas al final (150 filas).
-- Adicionalmente: 2 grupos de prueba, 10 membresias y sus permisos existentes.
-- No crea tablas ni elimina datos previos. No desactiva claves foraneas.
-- Ejecutar una sola vez: los usernames/RUT/referencias son deliberadamente unicos.
-- Si ocurre un error dentro de la carga, se revierte toda la transaccion.
-- Las migraciones deben incluir los campos historicos y las relaciones nuevas.
-- Login: seed_comprador01..05 y seed_vendedor01..05.
-- Password compartida SOLO DE PRUEBAS: EmpoPruebas2026!
-- Hash PBKDF2-SHA256 de Django; cuentas activas, sin staff ni superusuario.
-- Imagenes vacias: no se adjuntan archivos fisicos. Tokens de pasarela ficticios.
-- Ordenes 1-5: iniciales; otras 5: copias para pago con detalles historicos identicos.
-- Solicitudes 6-10: fixtures independientes para probar listados/estados.
-- Esas 5 solicitudes NO fueron generadas por enviar_solicitudes_desde_carrito:
-- no tienen detalle inicial y no apareceran en NuevaOrdenForm hasta vincularlas.
-- Se mantienen asi para respetar exactamente 10 solicitudes/ordenes/detalles.
-- Los pagos son intentos: un rechazo no suma una venta ni duplica el total.
-- Stock representa saldo actual; esta carga no reproduce todos los movimientos.
-- SQL directo NO ejecuta clean(), validadores, save() ni signals de Django.
-- MySQL no implementa el UniqueConstraint condicional de Solicitud; los datos
-- evitan duplicados pendientes, pero el script no agrega esa proteccion al motor.
-- El procedimiento usa LAST_INSERT_ID(), no presupone IDs libres ni consecutivos.

SET NAMES utf8mb4;

DELIMITER $$
CREATE PROCEDURE empo_seed_demo_10_20261109()
SQL SECURITY INVOKER
BEGIN
  DECLARE v_app_label VARCHAR(100);
  DECLARE v_num_apps INT DEFAULT 0;
  DECLARE v_num_tablas INT DEFAULT 0;
  DECLARE v_num_permisos INT DEFAULT 0;
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    RESIGNAL;
  END;

  IF DATABASE() IS NULL THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Selecciona primero una base de datos de pruebas.';
  END IF;

  SELECT COUNT(*) INTO v_num_tablas
  FROM information_schema.tables
  WHERE table_schema = DATABASE() AND engine = 'InnoDB'
    AND table_name IN ('auth_user', 'perfil_usuario', 'categoria', 'etiqueta', 'producto', 'etiqueta_producto', 'metodo_pago', 'pasarela_pago', 'carrito_compra', 'detalle_carrito', 'solicitud', 'orden_compra', 'detalle_orden', 'pago', 'transaccion_pago');

  IF v_num_tablas <> 15 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Faltan tablas migradas o alguna no usa InnoDB.';
  END IF;

  SELECT COUNT(DISTINCT app_label), MIN(app_label)
  INTO v_num_apps, v_app_label
  FROM django_content_type WHERE model = 'perfilusuario';

  IF v_num_apps <> 1 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'No se pudo identificar la app de PerfilUsuario. Ejecuta migrate.';
  END IF;

  SELECT COUNT(DISTINCT p.codename) INTO v_num_permisos
  FROM auth_permission p
  JOIN django_content_type ct ON ct.id = p.content_type_id
  WHERE ct.app_label = v_app_label AND p.codename IN ('view_carritocompra', 'add_detallecarrito', 'change_detallecarrito', 'delete_detallecarrito', 'view_solicitud', 'view_ordencompra', 'view_detalleorden', 'add_ordencompra', 'view_producto', 'add_producto', 'change_producto', 'change_solicitud', 'add_etiqueta', 'view_etiqueta', 'add_etiquetaproducto', 'delete_etiquetaproducto');

  IF v_num_permisos <> 16 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Faltan permisos Django requeridos. Ejecuta migrate.';
  END IF;

  START TRANSACTION;
  SET @seed_now = UTC_TIMESTAMP();

  -- 1. Diez cuentas: cinco compradores y cinco vendedores; ninguna es staff.

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_comprador01', 'Ana', 'Prueba', 'seed.comprador01@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u1 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_comprador02', 'Bruno', 'Prueba', 'seed.comprador02@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u2 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_comprador03', 'Carla', 'Prueba', 'seed.comprador03@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u3 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_comprador04', 'Diego', 'Prueba', 'seed.comprador04@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u4 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_comprador05', 'Elena', 'Prueba', 'seed.comprador05@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u5 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_vendedor01', 'Felipe', 'Demo', 'seed.vendedor01@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u6 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_vendedor02', 'Gabriela', 'Demo', 'seed.vendedor02@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u7 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_vendedor03', 'Hugo', 'Demo', 'seed.vendedor03@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u8 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_vendedor04', 'Isabel', 'Demo', 'seed.vendedor04@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u9 = LAST_INSERT_ID();

  INSERT INTO `auth_user` (`password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
  VALUES ('pbkdf2_sha256$1000000$EmpoDemo20261109$VO+BjsMtsGa/SOvkOWy1PH7d1ZXkGRZqT7nsHtrrbrU=', NULL, 0, 'seed_vendedor05', 'Javier', 'Demo', 'seed.vendedor05@example.invalid', 0, 1, DATE_SUB(@seed_now, INTERVAL 30 DAY));
  SET @u10 = LAST_INSERT_ID();


  -- 2. Diez perfiles. RUT ficticios con digito verificador valido; imagenes vacias.

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u1, '300000010', '+56900000001', 'Calle Ficticia 101', '', 'Chile', 'Copiapó', 'Atacama', '1000001', 'Comprador', 'Activo', '');
  SET @pf1 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u2, '300000029', '+56900000002', 'Calle Ficticia 102', '', 'Chile', 'La Serena', 'Coquimbo', '1000002', 'Comprador', 'Activo', '');
  SET @pf2 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u3, '300000037', '+56900000003', 'Calle Ficticia 103', '', 'Chile', 'Santiago', 'Metropolitana', '1000003', 'Comprador', 'Activo', '');
  SET @pf3 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u4, '300000045', '+56900000004', 'Calle Ficticia 104', '', 'Chile', 'Valparaíso', 'Valparaíso', '1000004', 'Comprador', 'Activo', '');
  SET @pf4 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u5, '300000053', '+56900000005', 'Calle Ficticia 105', '', 'Chile', 'Antofagasta', 'Antofagasta', '1000005', 'Comprador', 'Activo', '');
  SET @pf5 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u6, '300000061', '+56900000006', 'Calle Ficticia 106', '+56200000006', 'Chile', 'Copiapó', 'Atacama', '1000006', 'Vendedor', 'Activo', '');
  SET @pf6 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u7, '30000007K', '+56900000007', 'Calle Ficticia 107', '+56200000007', 'Chile', 'La Serena', 'Coquimbo', '1000007', 'Vendedor', 'Activo', '');
  SET @pf7 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u8, '300000088', '+56900000008', 'Calle Ficticia 108', '+56200000008', 'Chile', 'Santiago', 'Metropolitana', '1000008', 'Vendedor', 'Activo', '');
  SET @pf8 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u9, '300000096', '+56900000009', 'Calle Ficticia 109', '+56200000009', 'Chile', 'Valparaíso', 'Valparaíso', '1000009', 'Vendedor', 'Activo', '');
  SET @pf9 = LAST_INSERT_ID();

  INSERT INTO `perfil_usuario` (`id_usuario`, `rut`, `celular`, `direccion`, `telefono_fijo`, `pais`, `ciudad`, `region`, `codigo_postal`, `rol`, `estado`, `rutaImagen`)
  VALUES (@u10, '30000010K', '+56900000010', 'Calle Ficticia 110', '+56200000010', 'Chile', 'Antofagasta', 'Antofagasta', '1000010', 'Vendedor', 'Activo', '');
  SET @pf10 = LAST_INSERT_ID();


  -- 3. Diez categorias y diez etiquetas.

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Tecnología');
  SET @c1 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Hogar');
  SET @c2 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Libros');
  SET @c3 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Deportes');
  SET @c4 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Herramientas');
  SET @c5 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Jardinería');
  SET @c6 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Arte');
  SET @c7 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Juguetes');
  SET @c8 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Música');
  SET @c9 = LAST_INSERT_ID();

  INSERT INTO `categoria` (`nombre`)
  VALUES ('[DEMO] Accesorios');
  SET @c10 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Nuevo');
  SET @e1 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Oferta');
  SET @e2 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Artesanal');
  SET @e3 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Reciclado');
  SET @e4 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Local');
  SET @e5 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Edición limitada');
  SET @e6 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Reutilizable');
  SET @e7 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Ligero');
  SET @e8 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Compacto');
  SET @e9 = LAST_INSERT_ID();

  INSERT INTO `etiqueta` (`nombre`)
  VALUES ('[DEMO] Destacado');
  SET @e10 = LAST_INSERT_ID();


  -- 4. Diez productos; siete activos, uno agotado y dos inactivos.

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u6, @c1, '[DEMO] Teclado compacto', 'Producto ficticio de prueba: teclado compacto. No corresponde a una publicación comercial real.', 18000, 21, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 19 DAY));
  SET @p1 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u7, @c2, '[DEMO] Lámpara de escritorio', 'Producto ficticio de prueba: lámpara de escritorio. No corresponde a una publicación comercial real.', 12500, 22, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 18 DAY));
  SET @p2 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u8, @c3, '[DEMO] Libro de programación', 'Producto ficticio de prueba: libro de programación. No corresponde a una publicación comercial real.', 22000, 23, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 17 DAY));
  SET @p3 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u9, @c4, '[DEMO] Mancuernas de entrenamiento', 'Producto ficticio de prueba: mancuernas de entrenamiento. No corresponde a una publicación comercial real.', 30000, 24, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 16 DAY));
  SET @p4 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u10, @c5, '[DEMO] Kit de destornilladores', 'Producto ficticio de prueba: kit de destornilladores. No corresponde a una publicación comercial real.', 15990, 25, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 15 DAY));
  SET @p5 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u6, @c6, '[DEMO] Macetero reutilizable', 'Producto ficticio de prueba: macetero reutilizable. No corresponde a una publicación comercial real.', 8000, 26, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 14 DAY));
  SET @p6 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u7, @c7, '[DEMO] Cuaderno de dibujo', 'Producto ficticio de prueba: cuaderno de dibujo. No corresponde a una publicación comercial real.', 6500, 27, '', 'Activo', DATE_SUB(@seed_now, INTERVAL 13 DAY));
  SET @p7 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u8, @c8, '[DEMO] Rompecabezas de madera', 'Producto ficticio de prueba: rompecabezas de madera. No corresponde a una publicación comercial real.', 14500, 0, '', 'Agotado', DATE_SUB(@seed_now, INTERVAL 12 DAY));
  SET @p8 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u9, @c9, '[DEMO] Soporte para guitarra', 'Producto ficticio de prueba: soporte para guitarra. No corresponde a una publicación comercial real.', 11000, 10, '', 'Inactivo', DATE_SUB(@seed_now, INTERVAL 11 DAY));
  SET @p9 = LAST_INSERT_ID();

  INSERT INTO `producto` (`id_vendedor`, `id_categoria`, `nombre`, `descripcion`, `precio`, `stock`, `rutaImagen`, `estado`, `fecha_publicacion`)
  VALUES (@u10, @c10, '[DEMO] Mochila urbana', 'Producto ficticio de prueba: mochila urbana. No corresponde a una publicación comercial real.', 24990, 10, '', 'Inactivo', DATE_SUB(@seed_now, INTERVAL 10 DAY));
  SET @p10 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p1, @e1);
  SET @ep1 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p2, @e2);
  SET @ep2 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p3, @e3);
  SET @ep3 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p4, @e4);
  SET @ep4 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p5, @e5);
  SET @ep5 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p6, @e6);
  SET @ep6 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p7, @e7);
  SET @ep7 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p8, @e8);
  SET @ep8 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p9, @e9);
  SET @ep9 = LAST_INSERT_ID();

  INSERT INTO `etiqueta_producto` (`id_producto`, `id_etiqueta`)
  VALUES (@p10, @e10);
  SET @ep10 = LAST_INSERT_ID();


  -- 5. Diez metodos y diez pasarelas ficticias, sin credenciales reales.

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Débito', 'DEMO Proveedor 01', 'Activo');
  SET @m1 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Crédito', 'DEMO Proveedor 02', 'Activo');
  SET @m2 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Transferencia', 'DEMO Proveedor 03', 'Activo');
  SET @m3 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Prepago', 'DEMO Proveedor 04', 'Activo');
  SET @m4 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Billetera', 'DEMO Proveedor 05', 'Activo');
  SET @m5 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Débito', 'DEMO Proveedor 06', 'Activo');
  SET @m6 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Crédito', 'DEMO Proveedor 07', 'Activo');
  SET @m7 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Transferencia', 'DEMO Proveedor 08', 'Activo');
  SET @m8 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Prepago', 'DEMO Proveedor 09', 'Inactivo');
  SET @m9 = LAST_INSERT_ID();

  INSERT INTO `metodo_pago` (`tipo`, `proveedor`, `estado`)
  VALUES ('Billetera', 'DEMO Proveedor 10', 'Inactivo');
  SET @m10 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 01', 'Dirección ficticia de pruebas 1', 'DEMO_SIN_VALOR_01', 'Operativa');
  SET @g1 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 02', 'Dirección ficticia de pruebas 2', 'DEMO_SIN_VALOR_02', 'Operativa');
  SET @g2 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 03', 'Dirección ficticia de pruebas 3', 'DEMO_SIN_VALOR_03', 'Operativa');
  SET @g3 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 04', 'Dirección ficticia de pruebas 4', 'DEMO_SIN_VALOR_04', 'Operativa');
  SET @g4 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 05', 'Dirección ficticia de pruebas 5', 'DEMO_SIN_VALOR_05', 'Operativa');
  SET @g5 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 06', 'Dirección ficticia de pruebas 6', 'DEMO_SIN_VALOR_06', 'Operativa');
  SET @g6 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 07', 'Dirección ficticia de pruebas 7', 'DEMO_SIN_VALOR_07', 'Operativa');
  SET @g7 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 08', 'Dirección ficticia de pruebas 8', 'DEMO_SIN_VALOR_08', 'Operativa');
  SET @g8 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 09', 'Dirección ficticia de pruebas 9', 'DEMO_SIN_VALOR_09', 'Mantenimiento');
  SET @g9 = LAST_INSERT_ID();

  INSERT INTO `pasarela_pago` (`proveedor`, `direccion_facturacion`, `token_pago`, `estado`)
  VALUES ('DEMO Pasarela 10', 'Dirección ficticia de pruebas 10', 'DEMO_SIN_VALOR_10', 'Inactiva');
  SET @g10 = LAST_INSERT_ID();


  -- 6. Diez carritos activos, uno por cuenta; diez lineas, sin autocompras.

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u1, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart1 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u2, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart2 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u3, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart3 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u4, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart4 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u5, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart5 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u6, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart6 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u7, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart7 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u8, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart8 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u9, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart9 = LAST_INSERT_ID();

  INSERT INTO `carrito_compra` (`id_comprador`, `fecha`, `estado`)
  VALUES (@u10, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Activo');
  SET @cart10 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart1, @p1, 2, 18000);
  SET @dc1 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart2, @p2, 1, 12500);
  SET @dc2 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart3, @p3, 2, 22000);
  SET @dc3 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart4, @p4, 1, 30000);
  SET @dc4 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart5, @p5, 2, 15990);
  SET @dc5 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart6, @p2, 1, 12500);
  SET @dc6 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart7, @p3, 2, 22000);
  SET @dc7 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart8, @p4, 1, 30000);
  SET @dc8 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart9, @p5, 2, 15990);
  SET @dc9 = LAST_INSERT_ID();

  INSERT INTO `detalle_carrito` (`id_carrito`, `id_producto`, `cantidad`, `precio_unitario`)
  VALUES (@cart10, @p1, 1, 18000);
  SET @dc10 = LAST_INSERT_ID();


  -- 7. Diez solicitudes. 1-5 alimentan ordenes; 6-10 son casos aislados sin orden inicial.

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p1, @u1, 1, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Aceptada');
  SET @s1 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p2, @u2, 2, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Aceptada');
  SET @s2 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p3, @u3, 1, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Aceptada');
  SET @s3 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p4, @u4, 2, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Aceptada');
  SET @s4 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p5, @u5, 1, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Aceptada');
  SET @s5 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p6, @u1, 2, DATE_SUB(@seed_now, INTERVAL 2 DAY), 'Pendiente');
  SET @s6 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p7, @u2, 1, DATE_SUB(@seed_now, INTERVAL 2 DAY), 'Pendiente');
  SET @s7 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p8, @u3, 2, DATE_SUB(@seed_now, INTERVAL 2 DAY), 'Rechazada');
  SET @s8 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p9, @u4, 1, DATE_SUB(@seed_now, INTERVAL 2 DAY), 'Cancelada');
  SET @s9 = LAST_INSERT_ID();

  INSERT INTO `solicitud` (`id_producto`, `id_comprador`, `cantidad`, `fecha`, `estado`)
  VALUES (@p10, @u5, 2, DATE_SUB(@seed_now, INTERVAL 2 DAY), 'Aceptada');
  SET @s10 = LAST_INSERT_ID();


  -- 8. Diez ordenes: cinco iniciales y cinco de pago; diez detalles originales/copias.

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u1, NULL, NULL, NULL, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Pendiente_Aprobacion', 18000);
  SET @o1 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u2, NULL, NULL, NULL, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Pendiente_Aprobacion', 25000);
  SET @o2 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u3, NULL, NULL, NULL, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Pendiente_Aprobacion', 22000);
  SET @o3 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u4, NULL, NULL, NULL, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Pendiente_Aprobacion', 60000);
  SET @o4 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u5, NULL, NULL, NULL, DATE_SUB(@seed_now, INTERVAL 12 DAY), 'Pendiente_Aprobacion', 15990);
  SET @o5 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@o1, @p1, @s1, NULL, '[DEMO] Teclado compacto', 'Producto ficticio de prueba: teclado compacto. No corresponde a una publicación comercial real.', 1, 18000, 'Pendiente', 18000);
  SET @do1 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@o2, @p2, @s2, NULL, '[DEMO] Lámpara de escritorio', 'Producto ficticio de prueba: lámpara de escritorio. No corresponde a una publicación comercial real.', 2, 12500, 'Pendiente', 25000);
  SET @do2 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@o3, @p3, @s3, NULL, '[DEMO] Libro de programación', 'Producto ficticio de prueba: libro de programación. No corresponde a una publicación comercial real.', 1, 22000, 'Pendiente', 22000);
  SET @do3 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@o4, @p4, @s4, NULL, '[DEMO] Mancuernas de entrenamiento', 'Producto ficticio de prueba: mancuernas de entrenamiento. No corresponde a una publicación comercial real.', 2, 30000, 'Pendiente', 60000);
  SET @do4 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@o5, @p5, @s5, NULL, '[DEMO] Kit de destornilladores', 'Producto ficticio de prueba: kit de destornilladores. No corresponde a una publicación comercial real.', 1, 15990, 'Pendiente', 15990);
  SET @do5 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u1, @m1, @o1, @g1, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Pagada', 18000);
  SET @op1 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u2, @m2, @o2, @g2, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Pagada', 25000);
  SET @op2 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u3, @m3, @o3, @g3, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Pendiente_Pago', 22000);
  SET @op3 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u4, @m4, @o4, @g4, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Procesando', 60000);
  SET @op4 = LAST_INSERT_ID();

  INSERT INTO `orden_compra` (`id_usuario`, `id_metodo_pago`, `orden_origen_id`, `id_pasarela`, `fecha`, `estado`, `total`)
  VALUES (@u5, @m5, @o5, @g5, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Cancelada', 15990);
  SET @op5 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@op1, @p1, @s1, @do1, '[DEMO] Teclado compacto', 'Producto ficticio de prueba: teclado compacto. No corresponde a una publicación comercial real.', 1, 18000, 'Entregado', 18000);
  SET @dp1 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@op2, @p2, @s2, @do2, '[DEMO] Lámpara de escritorio', 'Producto ficticio de prueba: lámpara de escritorio. No corresponde a una publicación comercial real.', 2, 12500, 'Enviado', 25000);
  SET @dp2 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@op3, @p3, @s3, @do3, '[DEMO] Libro de programación', 'Producto ficticio de prueba: libro de programación. No corresponde a una publicación comercial real.', 1, 22000, 'Pendiente', 22000);
  SET @dp3 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@op4, @p4, @s4, @do4, '[DEMO] Mancuernas de entrenamiento', 'Producto ficticio de prueba: mancuernas de entrenamiento. No corresponde a una publicación comercial real.', 2, 30000, 'Pendiente', 60000);
  SET @dp4 = LAST_INSERT_ID();

  INSERT INTO `detalle_orden` (`id_orden`, `id_producto`, `id_solicitud`, `detalle_origen_id`, `nombre_producto`, `descripcion_producto`, `cantidad`, `precio_unitario`, `estado`, `subtotal`)
  VALUES (@op5, @p5, @s5, @do5, '[DEMO] Kit de destornilladores', 'Producto ficticio de prueba: kit de destornilladores. No corresponde a una publicación comercial real.', 1, 15990, 'Cancelado', 15990);
  SET @dp5 = LAST_INSERT_ID();


  -- 9. Diez intentos de pago: dos por orden de pago; diez transacciones simuladas.

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op1, 18000, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Rechazado');
  SET @pay1 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op1, 18000, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Aprobado');
  SET @pay2 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op2, 25000, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Rechazado');
  SET @pay3 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op2, 25000, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Aprobado');
  SET @pay4 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op3, 22000, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Rechazado');
  SET @pay5 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op3, 22000, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Pendiente');
  SET @pay6 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op4, 60000, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Rechazado');
  SET @pay7 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op4, 60000, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Procesando');
  SET @pay8 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op5, 15990, DATE_SUB(@seed_now, INTERVAL 3 DAY), 'Rechazado');
  SET @pay9 = LAST_INSERT_ID();

  INSERT INTO `pago` (`id_orden`, `monto`, `fecha_pago`, `estado`)
  VALUES (@op5, 15990, DATE_SUB(@seed_now, INTERVAL 1 DAY), 'Cancelado');
  SET @pay10 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g1, @pay1, 'EMPO-DEMO-20261109-001', DATE_SUB(@seed_now, INTERVAL 3 DAY), 'SIMULACION LOCAL: Rechazado. Sin cobro real.', 'Fallida');
  SET @t1 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g1, @pay2, 'EMPO-DEMO-20261109-002', DATE_SUB(@seed_now, INTERVAL 1 DAY), 'SIMULACION LOCAL: Aprobado. Sin cobro real.', 'Exitosa');
  SET @t2 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g2, @pay3, 'EMPO-DEMO-20261109-003', DATE_SUB(@seed_now, INTERVAL 3 DAY), 'SIMULACION LOCAL: Rechazado. Sin cobro real.', 'Fallida');
  SET @t3 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g2, @pay4, 'EMPO-DEMO-20261109-004', DATE_SUB(@seed_now, INTERVAL 1 DAY), 'SIMULACION LOCAL: Aprobado. Sin cobro real.', 'Exitosa');
  SET @t4 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g3, @pay5, 'EMPO-DEMO-20261109-005', DATE_SUB(@seed_now, INTERVAL 3 DAY), 'SIMULACION LOCAL: Rechazado. Sin cobro real.', 'Fallida');
  SET @t5 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g3, @pay6, 'EMPO-DEMO-20261109-006', DATE_SUB(@seed_now, INTERVAL 1 DAY), 'SIMULACION LOCAL: Pendiente. Sin cobro real.', 'Iniciada');
  SET @t6 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g4, @pay7, 'EMPO-DEMO-20261109-007', DATE_SUB(@seed_now, INTERVAL 3 DAY), 'SIMULACION LOCAL: Rechazado. Sin cobro real.', 'Fallida');
  SET @t7 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g4, @pay8, 'EMPO-DEMO-20261109-008', DATE_SUB(@seed_now, INTERVAL 1 DAY), 'SIMULACION LOCAL: Procesando. Sin cobro real.', 'Procesando');
  SET @t8 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g5, @pay9, 'EMPO-DEMO-20261109-009', DATE_SUB(@seed_now, INTERVAL 3 DAY), 'SIMULACION LOCAL: Rechazado. Sin cobro real.', 'Fallida');
  SET @t9 = LAST_INSERT_ID();

  INSERT INTO `transaccion_pago` (`id_pasarela`, `id_pago`, `codigo_referencia`, `fecha`, `resultado`, `estado`)
  VALUES (@g5, @pay10, 'EMPO-DEMO-20261109-010', DATE_SUB(@seed_now, INTERVAL 1 DAY), 'SIMULACION LOCAL: Cancelado. Sin cobro real.', 'Cancelada');
  SET @t10 = LAST_INSERT_ID();


  -- 10. Grupos exclusivos de pruebas; no se modifican los grupos reales.

  INSERT INTO auth_group (name) VALUES ('EMPO Demo Compradores');
  SET @grupo_compradores = LAST_INSERT_ID();
  INSERT INTO auth_group (name) VALUES ('EMPO Demo Vendedores');
  SET @grupo_vendedores = LAST_INSERT_ID();
  INSERT INTO auth_group_permissions (group_id, permission_id)
  SELECT @grupo_compradores, p.id
  FROM auth_permission p
  JOIN django_content_type ct ON ct.id = p.content_type_id
  WHERE ct.app_label = v_app_label
    AND p.codename IN ('view_carritocompra', 'add_detallecarrito', 'change_detallecarrito', 'delete_detallecarrito', 'view_solicitud', 'view_ordencompra', 'view_detalleorden', 'add_ordencompra');
  INSERT INTO auth_group_permissions (group_id, permission_id)
  SELECT @grupo_vendedores, p.id
  FROM auth_permission p
  JOIN django_content_type ct ON ct.id = p.content_type_id
  WHERE ct.app_label = v_app_label
    AND p.codename IN ('view_carritocompra', 'add_detallecarrito', 'change_detallecarrito', 'delete_detallecarrito', 'view_solicitud', 'view_ordencompra', 'view_detalleorden', 'add_ordencompra', 'view_producto', 'add_producto', 'change_producto', 'change_solicitud', 'add_etiqueta', 'view_etiqueta', 'add_etiquetaproducto', 'delete_etiquetaproducto');
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u1, @grupo_compradores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u2, @grupo_compradores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u3, @grupo_compradores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u4, @grupo_compradores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u5, @grupo_compradores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u6, @grupo_vendedores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u7, @grupo_vendedores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u8, @grupo_vendedores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u9, @grupo_vendedores);
  INSERT INTO auth_user_groups (user_id, group_id) VALUES (@u10, @grupo_vendedores);
  COMMIT;
END$$
DELIMITER ;

CALL empo_seed_demo_10_20261109();
DROP PROCEDURE empo_seed_demo_10_20261109;

-- Identificadores capturados de las diez cuentas nuevas.
SELECT id, username, email, is_staff, is_superuser
FROM auth_user WHERE id IN (@u1, @u2, @u3, @u4, @u5, @u6, @u7, @u8, @u9, @u10);

-- Recuento SOLO de las filas nuevas, no de los datos que ya existian.
SELECT 'auth_user' AS tabla, COUNT(*) AS registros_insertados FROM `auth_user` WHERE id IN (@u1, @u2, @u3, @u4, @u5, @u6, @u7, @u8, @u9, @u10)
UNION ALL
SELECT 'perfil_usuario' AS tabla, COUNT(*) AS registros_insertados FROM `perfil_usuario` WHERE id IN (@pf1, @pf2, @pf3, @pf4, @pf5, @pf6, @pf7, @pf8, @pf9, @pf10)
UNION ALL
SELECT 'categoria' AS tabla, COUNT(*) AS registros_insertados FROM `categoria` WHERE id IN (@c1, @c2, @c3, @c4, @c5, @c6, @c7, @c8, @c9, @c10)
UNION ALL
SELECT 'etiqueta' AS tabla, COUNT(*) AS registros_insertados FROM `etiqueta` WHERE id IN (@e1, @e2, @e3, @e4, @e5, @e6, @e7, @e8, @e9, @e10)
UNION ALL
SELECT 'producto' AS tabla, COUNT(*) AS registros_insertados FROM `producto` WHERE id IN (@p1, @p2, @p3, @p4, @p5, @p6, @p7, @p8, @p9, @p10)
UNION ALL
SELECT 'etiqueta_producto' AS tabla, COUNT(*) AS registros_insertados FROM `etiqueta_producto` WHERE id IN (@ep1, @ep2, @ep3, @ep4, @ep5, @ep6, @ep7, @ep8, @ep9, @ep10)
UNION ALL
SELECT 'metodo_pago' AS tabla, COUNT(*) AS registros_insertados FROM `metodo_pago` WHERE id IN (@m1, @m2, @m3, @m4, @m5, @m6, @m7, @m8, @m9, @m10)
UNION ALL
SELECT 'pasarela_pago' AS tabla, COUNT(*) AS registros_insertados FROM `pasarela_pago` WHERE id IN (@g1, @g2, @g3, @g4, @g5, @g6, @g7, @g8, @g9, @g10)
UNION ALL
SELECT 'carrito_compra' AS tabla, COUNT(*) AS registros_insertados FROM `carrito_compra` WHERE id IN (@cart1, @cart2, @cart3, @cart4, @cart5, @cart6, @cart7, @cart8, @cart9, @cart10)
UNION ALL
SELECT 'detalle_carrito' AS tabla, COUNT(*) AS registros_insertados FROM `detalle_carrito` WHERE id IN (@dc1, @dc2, @dc3, @dc4, @dc5, @dc6, @dc7, @dc8, @dc9, @dc10)
UNION ALL
SELECT 'solicitud' AS tabla, COUNT(*) AS registros_insertados FROM `solicitud` WHERE id IN (@s1, @s2, @s3, @s4, @s5, @s6, @s7, @s8, @s9, @s10)
UNION ALL
SELECT 'orden_compra' AS tabla, COUNT(*) AS registros_insertados FROM `orden_compra` WHERE id IN (@o1, @o2, @o3, @o4, @o5, @op1, @op2, @op3, @op4, @op5)
UNION ALL
SELECT 'detalle_orden' AS tabla, COUNT(*) AS registros_insertados FROM `detalle_orden` WHERE id IN (@do1, @do2, @do3, @do4, @do5, @dp1, @dp2, @dp3, @dp4, @dp5)
UNION ALL
SELECT 'pago' AS tabla, COUNT(*) AS registros_insertados FROM `pago` WHERE id IN (@pay1, @pay2, @pay3, @pay4, @pay5, @pay6, @pay7, @pay8, @pay9, @pay10)
UNION ALL
SELECT 'transaccion_pago' AS tabla, COUNT(*) AS registros_insertados FROM `transaccion_pago` WHERE id IN (@t1, @t2, @t3, @t4, @t5, @t6, @t7, @t8, @t9, @t10)
;
