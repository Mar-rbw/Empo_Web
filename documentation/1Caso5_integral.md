# PROGRAMACIÓN BACK END
Unidad 2 · Proyecto integrador
Caso 5 · Emprendimiento y catálogo de productos

## Contexto del cliente
Una red de emprendedores quiere un catálogo donde cada vendedor publique sus productos y los compradores hagan pedidos desde el sitio.
Tu tarea es construir el MVP de esta aplicación web con Django, avanzando por hitos durante las sesiones de clase. Este documento dice qué debe lograr la aplicación; las decisiones técnicas son tuyas.

## Quién usa la aplicación
* Visitante (sin sesión): ve la portada, el listado y el detalle de los productos.
* Vendedor (con sesión): publica y administra sus productos y responde los pedidos que recibe.
* Comprador (con sesión): hace pedidos de productos de otros vendedores y sigue su estado.
Recurso relacionado: []

## Entidades del caso
Son seis tablas:
* Los usuarios
* Las cuatro entidades de abajo y la tabla intermedia de las etiquetas.
  * Producto
  * Catálogo
  * Etiqueta
  * Solicitud

### Entidad	Representa	Datos sugeridos

| Entidad                                 | Representa                      | Datos sugeridos                                                                    |
| --------------------------------------- | ------------------------------- | ---------------------------------------------------------------------------------- |
| Principal: Producto(Dueño: El vendedor) | Un producto a la venta          | Nombre, descripción, precio, stock, estado(activo, agotado), fecha de publicación. |
| Catálogo: Categoría de producto         | Alimentos, artesanía, ropa      | Nombre                                                                             |
| Etiqueta: Eitqueta comercial            | Nuevo, Oferta, econlógico       | Nombre                                                                             |
| Solicitud: Pedido(lo crea el comprador) | Unidades pedidas de un producto | Producto, comprador, cantidad, fecha, estado(pendiente, aceptado, rechazado)       |

# Portada
Presenta la red, muestra los cuatro productos más recientes y tres contadores: productos activos, categorías y pedidos realizados.

## Reglas del caso
* El precio debe ser mayor que cero y el stock no puede ser negativo.
* La cantidad de un pedido no puede superar el stock; un comprador no puede tener dos pedidos pendientes del mismo producto ni pedir uno propio, y no se piden productos agotados.
* El vendedor acepta o rechaza los pedidos recibidos; el comprador solo puede cancelar los que siguen pendientes.
* Etiquetas: hasta cinco por registro. Catálogo: opcional; un registro puede quedar sin catálogo.

## Requisitos del proyecto
Son los mismos quince para todos los casos; solo cambia el negocio.

N.º	Bloque	La aplicación debe…	Criterio
1	Datos	Conectarse a una base de datos MySQL propia del proyecto	2.1.1
2	Datos	Tener modelos y migraciones de las cuatro entidades con todas sus relaciones, incluida la solicitud que une a dos usuarios	2.1.1
3	Datos	Administrar las cuatro entidades desde el panel de administración, con listado, filtro y búsqueda configurados	2.1.2
4	Páginas públicas	Tener una portada que presente el negocio y muestre los últimos registros publicados y tres contadores	2.1.3
5	Páginas públicas	Tener un listado con búsqueda en dos campos, filtro por catálogo, páginas de a cinco y sus relaciones visibles sin consultas innecesarias	2.1.3
6	Páginas públicas	Tener una página de detalle de cada registro con su catálogo, etiquetas, dueño y datos propios	2.1.3
7	Cuentas	Permitir registrarse (con correo no repetido), ingresar y cerrar sesión, con un menú distinto según haya sesión o no	2.1.4
8	Cuentas	Ofrecer “Mi cuenta”: ver y editar los datos personales y cambiar la contraseña	2.1.4
9	CRUD	Permitir crear, editar y eliminar la entidad principal con formularios propios, confirmación antes de eliminar, mensajes de resultado y una validación propia	2.1.3
10	CRUD	Dejar que solo el dueño modifique o elimine sus registros (el resto recibe “sin permiso”) y ofrecer “Mis registros”	2.1.4
11	CRUD	Permitir elegir catálogo y etiquetas al crear o editar, y crear catálogos desde el sitio	2.1.3
12	CRUD	Definir y justificar qué pasa con los registros cuando se elimina un catálogo	2.1.3
13	Interacción	Permitir que un usuario con sesión cree una solicitud sobre un registro ajeno, sin duplicarla y respetando las reglas del caso	2.1.4
14	Interacción	Ofrecer “Mis solicitudes” para ver las propias y cancelar las que siguen pendientes	2.1.3
15	Interacción	Ofrecer “Solicitudes recibidas” para que el dueño vea las de sus registros y cambie su estado	2.1.4


## Datos de prueba mínimos:
3 usuarios, 10 registros principales, 3 del catálogo, 5 etiquetas y 5 solicitudes en distintos estados.

# Hitos de avance
Cada hito se muestra al docente antes de terminar la clase. Quien se atrasa lo retoma en la sesión siguiente y avisa.
Hito	Nombre	Qué debe estar listo
Hito 1	Modelo y datos	Requisitos 1 a 3: base de datos conectada, cuatro entidades migradas con sus relaciones, panel de administración y datos de prueba mínimos.
Hito 2	Páginas públicas	Requisitos 4 a 6: portada, listado con búsqueda, filtro y paginación, y detalle de cada registro.
Hito 3	Cuentas y CRUD	Requisitos 7 a 9: registro, ingreso, cierre de sesión, “Mi cuenta” y crear, editar y eliminar con mensajes y validación propia.
Hito 4	Seguridad, catálogos y etiquetas	Requisitos 10 a 12: dueño de cada registro, bloqueo de lo ajeno, “Mis registros”, catálogo y etiquetas en los formularios y regla de eliminación del catálogo.
Hito 5	Solicitudes y cierre	Requisitos 13 a 15: crear solicitudes, “Mis solicitudes”, “Solicitudes recibidas” y revisión final de los quince requisitos.
Cómo se evalúa
La evaluación es individual, se hace sobre tu propia aplicación y corresponde a la Evaluación Sumativa 3 (criterios 2.1.1, 2.1.3 y 2.1.4).
Parte	Peso	Qué se hace
Ejercicio práctico	50 %	Se pide un cambio sobre tu proyecto (por ejemplo un dato nuevo, otro filtro o una regla de permiso distinta) y lo desarrollas y pruebas en el momento.
Preguntas individuales	50 %	El docente pregunta sobre tu código: qué hace cada parte, por qué se decidió así y qué pasaría si cambiara.
