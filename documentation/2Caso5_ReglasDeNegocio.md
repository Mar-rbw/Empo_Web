## Contexto del cliente
Una red de emprendedores quiere un catálogo donde cada vendedor publique sus productos y los compradores hagan pedidos desde el sitio.
Tu tarea es construir el MVP de esta aplicación web con Django, avanzando por hitos durante las sesiones de clase. Este documento dice qué debe lograr la aplicación; las decisiones técnicas son tuyas.

## Quién usa la aplicación
•	Visitante (sin sesión): ve la portada, el listado y el detalle de los productos.
•	Vendedor (con sesión): publica y administra sus productos y responde los pedidos que recibe.
•	Comprador (con sesión): hace pedidos de productos de otros vendedores y sigue su estado.

## Reglas del caso
* El precio debe ser mayor que cero y el stock no puede ser negativo.
* La cantidad de un pedido no puede superar el stock; un comprador no puede tener dos pedidos pendientes del mismo producto **ni pedir uno propio**, y no se piden productos agotados.
* El vendedor acepta o rechaza los pedidos recibidos; el comprador solo puede cancelar los que siguen pendientes.
* Etiquetas: hasta cinco por registro. Catálogo: opcional; un registro puede quedar sin catálogo.

## Requerimiento detectados
* El usuario se le debe presentar la red
* El usuario se le debe poder mostrar los cuatro productos más recientes
* El usuario puede navegar sin tener una sesión
* El usuario puede ver el listado de los productos
* El usuario puede ver los detalles de los productos
* El usuario puede ver las categorias
* El vendedor puede registrar su usuario
* El vendedor puede publicar productos
* El vendedor puede administrar sus productos
* El vendedor puede responder los pedidos que recibe
* El vendedor debe poner los precios a precio mayor que cero
* El vendedor no puede tener stock negativo
* El vendedor acepta o rechaza los pedidos recibidos
* El vendedor puede opcionalmente asignar desde ninguna hasta 5 etiquetas por registro de producto
* El comprador puede registrar su usuario
* El comprador puede pedir un producto de uno más vendedores a la vez
* El comprador puede seguir su estado
* El comprador no puede comprar una cantidad mayor al stock
* El comprador no puede tener 2 pedidos pendientes del mismo producto ni pedir uno propio
* El comprador no debe poder pedirse a uno mismo
* El comprador no pude pedir productos agotados
* El comprador solo puede cancelar un pedido que siguen pendientes.
* El comprador puede ver pedidos realizados


# Portada
Presenta la red, muestra los cuatro productos más recientes y tres contadores: **productos activos**, categorías y pedidos realizados.

# Listado de requerimientos

| ID  | Titulo             | Caracterstica                                  | Como             | Quiero                 | Para                           | Numero escenario | Escenario                                    | Dado                                                                  | Cuando                                                                                                     | Entonces                                           |
| --- | ------------------ | ---------------------------------------------- | ---------------- | ---------------------- | ------------------------------ | ---------------- | -------------------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| 1   | Esto es un ejemplo | Nombre de la funcionalidad/Historia de usuario | [Rol de usuario] | [Acción/Funcionalidad] | [Beneficio o valor de negocio] |                  | Descripción del escenario de prueba dinámico | Dado que el usuario se encuentra en[Conxtexto inicial o precondición] | Cuando el usuario introduce el <Parámetro_1> y el <Parámetro_2> Y hace clic en el botón [Acción adicional] | El sistema debería mostrar el <resultado_esperado> |
|     |                    |                                                |                  |                        |                                |                  |                                              |                                                                       |                                                                                                            |                                                    |


# Listado de requerimientos — Empo_DB_1

![[Pasted image 20261020123244.png]]


Proyecto: Plataforma web de catálogo y compra para una red de emprendedores desarrollada con Django.

El siguiente listado reúne los requerimientos funcionales y las reglas de negocio del proyecto, organizados por módulos y expresados como historias de usuario con escenarios de aceptación, siguiendo la estructura de la tabla que compartiste.

## 1. Requerimientos funcionales

### RF-01. Portada y catálogo público

|ID|Título|Característica|Como|Quiero|Para|
|---|---|---|---|---|---|
|RF-01|Presentación de la red|Portada|Visitante|Conocer la red de emprendedores|Entender el propósito de la plataforma|
|RF-02|Productos recientes|Portada|Visitante|Ver los cuatro productos más recientes|Descubrir nuevas publicaciones|
|RF-03|Contadores de la portada|Estadísticas|Visitante|Ver la cantidad de productos activos, categorías y pedidos realizados|Conocer la actividad de la red|
|RF-04|Listado de productos|Catálogo|Visitante|Consultar los productos publicados|Encontrar productos de interés|
|RF-05|Detalle del producto|Catálogo|Visitante|Ver la descripción, precio, stock y vendedor de un producto|Evaluar si desea comprarlo|
|RF-06|Consulta de categorías|Categorías|Visitante|Ver las categorías registradas|Encontrar productos relacionados|
|RF-07|Consulta de etiquetas|Etiquetas|Visitante|Identificar las etiquetas de un producto|Encontrar productos por características comunes|

### RF-02. Registro y autenticación

|ID|Título|Característica|Como|Quiero|Para|
|---|---|---|---|---|---|
|RF-08|Registro de vendedor|Usuarios|Visitante|Crear una cuenta de vendedor|Publicar y administrar productos|
|RF-09|Registro de comprador|Usuarios|Visitante|Crear una cuenta de comprador|Realizar pedidos|
|RF-10|Inicio de sesión|Autenticación|Usuario registrado|Iniciar sesión con mis credenciales|Acceder a las funcionalidades de mi rol|
|RF-11|Cierre de sesión|Autenticación|Usuario autenticado|Cerrar mi sesión|Proteger el acceso a mi cuenta|
|RF-12|Gestión de perfil|Usuarios|Usuario registrado|Consultar y actualizar mis datos personales|Mantener mi información vigente|

### RF-03. Administración de productos

|ID|Título|Característica|Como|Quiero|Para|
|---|---|---|---|---|---|
|RF-13|Publicación de productos|Productos|Vendedor|Registrar un producto con nombre, descripción, precio y stock|Ofrecer productos a los compradores|
|RF-14|Edición de productos|Productos|Vendedor|Modificar mis productos|Mantener actualizada su información|
|RF-15|Desactivación de productos|Productos|Vendedor|Desactivar mis productos|Evitar que se realicen nuevas solicitudes|
|RF-16|Asignación de categoría|Categorías|Vendedor|Asociar opcionalmente una categoría a un producto|Organizar el catálogo|
|RF-17|Asignación de etiquetas|Etiquetas|Vendedor|Asignar entre cero y cinco etiquetas a un producto|Describir sus características|
|RF-18|Consulta de mis productos|Productos|Vendedor|Ver los productos que he publicado|Administrar mi catálogo|
|RF-19|Validación del precio|Productos|Vendedor|Registrar precios mayores que cero|Evitar precios inválidos|
|RF-20|Validación del stock|Productos|Vendedor|Mantener cantidades de stock no negativas|Evitar inventarios inválidos|

### RF-04. Carrito y solicitudes de compra

|ID|Título|Característica|Como|Quiero|Para|
|---|---|---|---|---|---|
|RF-21|Creación del carrito|Carrito|Comprador|Crear un carrito de compra|Preparar una compra|
|RF-22|Agregar productos|Carrito|Comprador|Agregar productos y cantidades al carrito|Seleccionar los productos que deseo|
|RF-23|Modificar carrito|Carrito|Comprador|Cambiar cantidades o eliminar productos|Ajustar mi compra antes de confirmarla|
|RF-24|Compra a varios vendedores|Carrito y órdenes|Comprador|Comprar productos de distintos vendedores en una misma operación|Centralizar mi compra|
|RF-25|Generación de solicitudes|Solicitudes|Comprador|Confirmar mi selección para generar solicitudes de compra|Enviar pedidos a los vendedores correspondientes|
|RF-26|Validación de cantidad|Solicitudes|Comprador|Solicitar una cantidad que no supere el stock disponible|Evitar pedidos imposibles de atender|
|RF-27|Validación de propiedad|Solicitudes|Comprador|Solicitar productos publicados por otros vendedores|Evitar comprar mis propios productos|
|RF-28|Prevención de solicitudes duplicadas|Solicitudes|Comprador|Mantener una sola solicitud pendiente por producto|Evitar duplicaciones de pedidos|
|RF-29|Validación de productos agotados|Solicitudes|Comprador|Solicitar únicamente productos con stock disponible|Evitar compras sin existencias|

### RF-05. Administración y seguimiento de pedidos

|ID|Título|Característica|Como|Quiero|Para|
|---|---|---|---|---|---|
|RF-30|Consulta de solicitudes recibidas|Solicitudes|Vendedor|Ver las solicitudes de mis productos|Gestionar las compras de mis clientes|
|RF-31|Aceptación de solicitudes|Solicitudes|Vendedor|Aceptar una solicitud pendiente|Confirmar que puedo atender el pedido|
|RF-32|Rechazo de solicitudes|Solicitudes|Vendedor|Rechazar una solicitud pendiente|Informar que no puedo atenderla|
|RF-33|Cancelación de solicitudes|Solicitudes|Comprador|Cancelar una solicitud propia que siga pendiente|Retirar una solicitud no confirmada|
|RF-34|Historial de pedidos|Pedidos|Comprador|Consultar mis pedidos realizados|Revisar mis compras|
|RF-35|Seguimiento del estado|Pedidos|Comprador|Ver el estado actualizado de cada pedido|Conocer el resultado de mis solicitudes|
|RF-36|Actualización del stock|Inventario|Sistema|Reservar o descontar las unidades solicitadas y liberar las correspondientes al rechazo o cancelación|Mantener el inventario consistente|

### RF-06. Órdenes de compra y pagos

Estos requerimientos corresponden al modelo de datos completo. La integración con una pasarela real puede implementarse en una etapa posterior del MVP.

|ID|Título|Característica|Como|Quiero|Para|
|---|---|---|---|---|---|
|RF-37|Generación de órdenes|Órdenes de compra|Comprador|Generar una orden a partir de los productos confirmados|Registrar formalmente la compra|
|RF-38|Detalle de orden|Órdenes de compra|Comprador|Consultar los productos, cantidades, precios y subtotales de una orden|Conocer el detalle de mi compra|
|RF-39|Registro de método de pago|Pagos|Comprador|Seleccionar un método de pago disponible|Indicar cómo deseo pagar|
|RF-40|Registro del pago|Pagos|Sistema|Registrar el monto, fecha y estado del pago|Mantener trazabilidad de la operación|
|RF-41|Registro de transacciones|Pagos|Sistema|Registrar la referencia y el resultado de cada transacción|Consultar el resultado de los pagos|
|RF-42|Consulta del estado de pago|Pagos|Comprador|Consultar si un pago está pendiente, aprobado o rechazado|Conocer el resultado de la operación|

## 2. Escenarios de aceptación

Los siguientes escenarios completan los campos Número de escenario, Escenario, Dado, Cuando y Entonces de la matriz solicitada.

| ID    | N.º escenario | Escenario                        | Dado                                                              | Cuando                                                         | Entonces                                                                     |
| ----- | ------------- | -------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| RF-01 | 1             | Mostrar la portada               | El visitante accede al sitio sin sesión                           | Carga la página principal                                      | Se presenta la red y sus principales estadísticas                            |
| RF-02 | 1             | Mostrar productos recientes      | Existen productos publicados                                      | Se abre la portada                                             | Se muestran hasta cuatro productos ordenados del más reciente al más antiguo |
| RF-03 | 1             | Mostrar contadores               | Existen productos, categorías y pedidos registrados               | Se carga la portada                                            | Se muestran los tres contadores según sus criterios definidos                |
| RF-04 | 1             | Consultar catálogo               | Existen productos activos                                         | El visitante abre el catálogo                                  | Se muestra el listado de productos activos                                   |
| RF-05 | 1             | Consultar detalle                | Existe un producto activo                                         | El visitante selecciona el producto                            | Se muestra su información y disponibilidad                                   |
| RF-06 | 1             | Consultar categorías             | Existen categorías registradas                                    | El visitante accede a categorías                               | Se muestran las categorías disponibles                                       |
| RF-07 | 1             | Consultar etiquetas              | Un producto tiene etiquetas asignadas                             | El visitante abre su detalle                                   | Se muestran las etiquetas asociadas                                          |
| RF-08 | 1             | Registrar vendedor               | El visitante no tiene una cuenta registrada                       | Completa el formulario con datos válidos y un rol de vendedor  | Se crea la cuenta y su perfil de vendedor                                    |
| RF-09 | 1             | Registrar comprador              | El visitante no tiene una cuenta registrada                       | Completa el formulario con datos válidos y un rol de comprador | Se crea la cuenta y su perfil de comprador                                   |
| RF-10 | 1             | Iniciar sesión                   | El usuario tiene una cuenta válida                                | Ingresa sus credenciales correctas                             | Accede a las funcionalidades autorizadas                                     |
| RF-11 | 1             | Cerrar sesión                    | El usuario tiene una sesión activa                                | Selecciona cerrar sesión                                       | La sesión finaliza                                                           |
| RF-12 | 1             | Actualizar perfil                | El usuario está autenticado                                       | Modifica sus datos con valores válidos                         | Se guardan los cambios de su propio perfil                                   |
| RF-13 | 1             | Publicar producto válido         | El usuario tiene rol de vendedor                                  | Registra un producto con precio positivo y stock válido        | Se crea el producto asociado al vendedor                                     |
| RF-14 | 1             | Editar producto propio           | El vendedor posee un producto                                     | Modifica sus datos con valores válidos                         | Se actualiza el producto                                                     |
| RF-15 | 1             | Desactivar producto              | El vendedor posee un producto activo                              | Solicita desactivarlo                                          | El producto deja de estar disponible para nuevas solicitudes                 |
| RF-16 | 1             | Registrar producto sin categoría | El vendedor está creando un producto                              | Lo guarda sin seleccionar categoría                            | El producto se registra sin categoría                                        |
| RF-17 | 1             | Asignar etiquetas válidas        | El vendedor está creando o editando un producto                   | Asigna entre cero y cinco etiquetas                            | Se guardan las etiquetas seleccionadas                                       |
| RF-18 | 1             | Consultar productos propios      | El vendedor tiene productos registrados                           | Abre su panel de productos                                     | Solo ve los productos que administra                                         |
| RF-19 | 1             | Rechazar precio inválido         | El vendedor está creando un producto                              | Ingresa un precio igual o menor que cero                       | El sistema rechaza el registro                                               |
| RF-20 | 1             | Rechazar stock negativo          | El vendedor está creando o editando un producto                   | Intenta ingresar stock negativo                                | El sistema rechaza el valor                                                  |
| RF-21 | 1             | Crear carrito                    | El comprador inició sesión                                        | Inicia una compra                                              | El sistema crea o recupera su carrito activo                                 |
| RF-22 | 1             | Agregar producto al carrito      | El comprador tiene un carrito y el producto está disponible       | Agrega una cantidad válida                                     | El producto queda incluido con la cantidad seleccionada                      |
| RF-23 | 1             | Modificar carrito                | El carrito contiene productos                                     | Cambia una cantidad o elimina una línea                        | El carrito refleja los cambios                                               |
| RF-24 | 1             | Comprar a varios vendedores      | El carrito contiene productos disponibles de distintos vendedores | Confirma la compra                                             | Se generan las solicitudes y los detalles correspondientes a cada vendedor   |
| RF-25 | 1             | Crear solicitud                  | El comprador seleccionó productos válidos                         | Confirma la compra                                             | Se registran las solicitudes correspondientes                                |
| RF-26 | 1             | Superar stock disponible         | Un producto tiene stock limitado                                  | El comprador solicita una cantidad mayor                       | Se rechaza la solicitud y no se confirma una reserva inválida                |
| RF-27 | 1             | Solicitar producto propio        | El comprador intenta pedir un producto de su perfil de vendedor   | Confirma la solicitud                                          | El sistema rechaza la operación                                              |
| RF-28 | 1             | Duplicar solicitud pendiente     | El comprador ya tiene una solicitud pendiente del producto        | Intenta crear otra solicitud pendiente para ese producto       | El sistema impide el duplicado                                               |
| RF-29 | 1             | Solicitar producto agotado       | El producto tiene stock cero o está inactivo                      | El comprador intenta solicitarlo                               | El sistema rechaza la operación                                              |
| RF-30 | 1             | Consultar solicitudes recibidas  | El vendedor tiene solicitudes asociadas a sus productos           | Abre su panel de solicitudes                                   | Solo se muestran solicitudes de sus productos                                |
| RF-31 | 1             | Aceptar solicitud                | El vendedor tiene una solicitud pendiente válida                  | La acepta                                                      | El estado cambia a aceptado y se confirma la reserva                         |
| RF-32 | 1             | Rechazar solicitud               | El vendedor tiene una solicitud pendiente                         | La rechaza                                                     | El estado cambia a rechazado y se libera el stock reservado                  |
| RF-33 | 1             | Cancelar solicitud pendiente     | El comprador es dueño de una solicitud pendiente                  | Solicita cancelarla                                            | El estado cambia a cancelado y se libera la reserva                          |
| RF-34 | 1             | Consultar historial              | El comprador ha realizado pedidos                                 | Abre su historial                                              | Solo se muestran sus propios pedidos                                         |
| RF-35 | 1             | Consultar estado                 | El comprador tiene solicitudes registradas                        | Consulta un pedido                                             | Se muestra su estado actual                                                  |
| RF-36 | 1             | Actualizar inventario            | Se crea, acepta, rechaza o cancela una solicitud                  | Se ejecuta la transición correspondiente                       | El stock queda consistente sin descuentos o devoluciones duplicados          |
| RF-37 | 1             | Generar orden                    | Hay una compra confirmada según las reglas del sistema            | Se genera la orden                                             | Se registra la orden asociada al comprador                                   |
| RF-38 | 1             | Consultar detalle de orden       | Existe una orden registrada                                       | El comprador abre su detalle                                   | Se muestran las líneas, cantidades, precios y subtotales                     |
| RF-39 | 1             | Seleccionar método de pago       | Hay métodos de pago disponibles                                   | El comprador selecciona uno                                    | Se asocia el método elegido a la orden                                       |
| RF-40 | 1             | Registrar pago                   | Se inicia un proceso de pago                                      | El proveedor devuelve un resultado verificable                 | Se registra el monto, la fecha y el estado                                   |
| RF-41 | 1             | Registrar transacción            | Se procesa un intento de pago                                     | El proveedor devuelve una referencia y resultado               | Se guarda la referencia y el resultado de la transacción                     |
| RF-42 | 1             | Consultar pago                   | Existe una orden con información de pago                          | El comprador consulta el estado                                | Se muestra el estado registrado del pago                                     |

## 3. Requerimientos no funcionales

Además de las funcionalidades, el sistema debe cumplir condiciones de seguridad, integridad y mantenibilidad.

| ID     | Requerimiento              | Criterio de aceptación                                                                                                    |
| ------ | -------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| RNF-01 | Seguridad de contraseñas   | Las contraseñas se gestionan mediante el sistema de autenticación de Django y nunca se almacenan en texto plano.          |
| RNF-02 | Control de acceso          | Cada rol solo puede ejecutar las acciones autorizadas.                                                                    |
| RNF-03 | Protección de datos        | Los usuarios solo pueden consultar y modificar la información privada que les corresponde.                                |
| RNF-04 | Integridad de datos        | Se aplican validaciones en servidor y restricciones de base de datos para precios, stock y relaciones únicas.             |
| RNF-05 | Consistencia de inventario | La creación y resolución de solicitudes se realiza mediante operaciones atómicas cuando se modifica el stock.             |
| RNF-06 | Integridad de pagos        | Los estados de pago se actualizan con resultados verificados del proveedor y se conserva la referencia de la transacción. |
| RNF-07 | Usabilidad                 | La aplicación presenta formularios, mensajes de error y confirmaciones comprensibles.                                     |
| RNF-08 | Mantenibilidad             | El código se organiza en aplicaciones Django separadas por responsabilidad.                                               |
| RNF-09 | Compatibilidad             | Las páginas principales funcionan en navegadores modernos y en pantallas de escritorio y móviles.                         |
| RNF-10 | Trazabilidad               | Los productos, solicitudes, órdenes y pagos mantienen identificadores y fechas para facilitar su seguimiento.             |

## 4. Reglas de negocio transversales

Estas reglas deben aplicarse aunque una operación se intente realizar directamente mediante una petición HTTP, y no solo desde la interfaz.

1. El precio de un producto debe ser mayor que cero.
    
2. El stock debe ser mayor o igual que cero.
    
3. La cantidad solicitada debe ser un entero positivo y no superar el stock disponible.
    
4. Un comprador no puede solicitar sus propios productos.
    
5. Un comprador no puede tener dos solicitudes pendientes del mismo producto.
    
6. No se pueden solicitar productos agotados ni productos inactivos.
    
7. El vendedor solo puede aceptar o rechazar solicitudes de sus propios productos.
    
8. El comprador solo puede cancelar solicitudes propias que estén pendientes.
    
9. Cada producto puede tener cero o una categoría y hasta cinco etiquetas.
    
10. Los precios unitarios deben conservarse en las líneas de pedido para mantener el importe histórico aunque el precio del catálogo cambie.
    
11. El stock reservado debe liberarse una sola vez cuando corresponda.
    
12. Los datos sensibles de pago deben gestionarse mediante mecanismos seguros del proveedor, sin almacenar números de tarjeta ni credenciales bancarias.
    
13. Una orden puede agrupar productos de distintos vendedores, pero cada vendedor debe poder gestionar exclusivamente las solicitudes correspondientes a sus productos.
    

## 5. Priorización para el MVP

|Prioridad|Requerimientos|Hito|
|---|---|---|
|P1 — Esencial|RF-01 a RF-20|Portada, catálogo, usuarios y productos|
|P1 — Esencial|RF-21 a RF-36|Carrito, solicitudes, inventario y seguimiento|
|P2 — Ampliación|RF-37 y RF-38|Órdenes de compra y detalles|
|P2 — Ampliación|RF-39 a RF-42|Métodos de pago, pagos y transacciones|