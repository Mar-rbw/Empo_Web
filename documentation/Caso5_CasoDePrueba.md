# Casos de prueba — Empo_DB_1

Proyecto: Plataforma web de catálogo y compra para una red de emprendedores desarrollada con Django.

Los siguientes casos de prueba se basan en los 42 requerimientos funcionales y las reglas de negocio definidas anteriormente. Están diseñados para comprobar el funcionamiento del sistema, detectar errores y validar que cada rol tenga acceso únicamente a las funcionalidades que le corresponden.

Criterios para registrar los resultados:

- Resultado real: se completa durante la ejecución de la prueba.
    
- Estado de la prueba: se registra como `Pendiente`, `Aprobado` o `Fallido`.
    
- Entorno: Django en desarrollo, navegador web y base de datos de pruebas.
    
- Los casos se ejecutan con datos de prueba, sin utilizar información personal o bancaria real.
    

## 1. Casos de prueba de portada y catálogo

|ID|Escenario de Prueba|Pasos de la prueba|Requisitos previos|Entorno|Datos de prueba|Resultados esperados|Resultados reales|Estado de la prueba|
|---|---|---|---|---|---|---|---|---|
|CP-001|Visualizar portada|1. Abrir la página principal. 2. Revisar la presentación y las estadísticas.|Aplicación disponible.|Django, navegador web y SQLite de pruebas.|URL de portada.|Se muestra la presentación de la red y los tres contadores.|Por ejecutar.|Pendiente|
|CP-002|Mostrar cuatro productos recientes|1. Registrar cinco productos con fechas diferentes. 2. Abrir la portada. 3. Comparar el orden.|Existen cinco productos activos.|Navegador y base de datos de pruebas.|P1, P2, P3, P4 y P5, con fechas distintas.|Se muestran los cuatro productos más recientes, ordenados de más nuevo a más antiguo.|Por ejecutar.|Pendiente|
|CP-003|Mostrar menos de cuatro productos|1. Dejar registrados dos productos activos. 2. Abrir la portada.|Existen dos productos activos.|Navegador y base de datos de pruebas.|Dos productos publicados.|Se muestran los dos productos existentes sin errores.|Por ejecutar.|Pendiente|
|CP-004|Verificar contadores|1. Registrar productos activos e inactivos. 2. Crear categorías y pedidos. 3. Abrir la portada.|Existen registros de prueba.|Django y base de datos de pruebas.|3 productos activos, 2 inactivos, 4 categorías y 6 pedidos.|Los contadores muestran las cantidades correctas según los criterios definidos.|Por ejecutar.|Pendiente|
|CP-005|Consultar catálogo sin sesión|1. Cerrar sesión. 2. Acceder al listado de productos.|Hay productos publicados.|Navegador web.|Usuario anónimo.|Se permite consultar el catálogo público sin autenticación.|Por ejecutar.|Pendiente|
|CP-006|Consultar detalle de producto|1. Abrir el catálogo. 2. Seleccionar un producto.|Existe un producto activo.|Navegador web.|Producto: Cuaderno artesanal; precio: $5.000; stock: 10.|Se muestran nombre, descripción, precio, stock, vendedor y categoría si corresponde.|Por ejecutar.|Pendiente|
|CP-007|Consultar categorías|1. Acceder a la sección de categorías. 2. Seleccionar una categoría.|Existen categorías y productos asociados.|Navegador web.|Categoría: Artesanía.|Se muestran las categorías y sus productos asociados.|Por ejecutar.|Pendiente|
|CP-008|Consultar etiquetas|1. Abrir el detalle de un producto con etiquetas.|Producto con etiquetas asignadas.|Navegador web.|Etiquetas: artesanal, reciclado.|Se muestran las etiquetas asociadas al producto.|Por ejecutar.|Pendiente|

## 2. Casos de prueba de usuarios y autenticación

|ID|Escenario de Prueba|Pasos de la prueba|Requisitos previos|Entorno|Datos de prueba|Resultados esperados|Resultados reales|Estado de la prueba|
|---|---|---|---|---|---|---|---|---|
|CP-009|Registrar vendedor|1. Abrir el formulario de registro. 2. Ingresar datos válidos. 3. Seleccionar el rol vendedor. 4. Enviar.|Correo y RUT no registrados.|Django y navegador web.|Usuario: vendedor01; rol: vendedor; correo de prueba único.|Se crea la cuenta y el perfil de vendedor.|Por ejecutar.|Pendiente|
|CP-010|Registrar comprador|1. Abrir el registro. 2. Ingresar datos válidos. 3. Seleccionar comprador. 4. Enviar.|Correo y RUT no registrados.|Django y navegador web.|Usuario: comprador01; rol: comprador.|Se crea la cuenta y el perfil de comprador.|Por ejecutar.|Pendiente|
|CP-011|Rechazar correo duplicado|1. Registrar una cuenta. 2. Intentar registrar otra con el mismo correo.|Existe una cuenta con ese correo.|Django y base de datos de pruebas.|Correo: prueba@example.com.|El sistema rechaza el registro duplicado.|Por ejecutar.|Pendiente|
|CP-012|Rechazar RUT duplicado|1. Registrar un usuario. 2. Intentar registrar otro con el mismo RUT.|Existe un usuario con ese RUT.|Django y base de datos de pruebas.|RUT de prueba previamente registrado.|El sistema rechaza el RUT duplicado.|Por ejecutar.|Pendiente|
|CP-013|Iniciar sesión correctamente|1. Abrir inicio de sesión. 2. Ingresar credenciales válidas. 3. Enviar.|Usuario activo registrado.|Django y navegador web.|Usuario: comprador01; contraseña de prueba válida.|Se inicia la sesión y se accede a las funciones autorizadas.|Por ejecutar.|Pendiente|
|CP-014|Rechazar credenciales incorrectas|1. Abrir inicio de sesión. 2. Ingresar una contraseña incorrecta.|Existe un usuario registrado.|Django y navegador web.|Usuario válido y contraseña incorrecta.|Se rechaza el acceso y se muestra un mensaje apropiado.|Por ejecutar.|Pendiente|
|CP-015|Cerrar sesión|1. Iniciar sesión. 2. Seleccionar cerrar sesión. 3. Intentar acceder a una página privada.|Usuario autenticado.|Django y navegador web.|Cuenta de prueba.|La sesión finaliza y las páginas privadas requieren autenticación.|Por ejecutar.|Pendiente|
|CP-016|Verificar almacenamiento de contraseñas|1. Registrar un usuario. 2. Inspeccionar el campo de contraseña almacenado.|Sistema de autenticación de Django configurado.|Base de datos de pruebas.|Contraseña ficticia de prueba.|La contraseña no se almacena en texto plano; Django utiliza su mecanismo de hash.|Por ejecutar.|Pendiente|
|CP-017|Actualizar perfil propio|1. Iniciar sesión. 2. Abrir el perfil. 3. Modificar datos válidos. 4. Guardar.|Usuario autenticado.|Django y navegador web.|Nueva dirección de prueba.|Los cambios se guardan en el perfil del usuario autenticado.|Por ejecutar.|Pendiente|

## 3. Casos de prueba de publicación y administración de productos

|ID|Escenario de Prueba|Pasos de la prueba|Requisitos previos|Entorno|Datos de prueba|Resultados esperados|Resultados reales|Estado de la prueba|
|---|---|---|---|---|---|---|---|---|
|CP-018|Publicar producto válido|1. Iniciar sesión como vendedor. 2. Abrir formulario. 3. Ingresar datos válidos. 4. Guardar.|Vendedor autenticado.|Django y navegador web.|Nombre: Vela artesanal; precio: $4.500; stock: 20.|El producto se guarda asociado al vendedor.|Por ejecutar.|Pendiente|
|CP-019|Rechazar precio cero|1. Abrir formulario de producto. 2. Ingresar precio cero. 3. Enviar.|Vendedor autenticado.|Django y base de datos de pruebas.|Precio: 0.|El sistema rechaza el producto y muestra un error de validación.|Por ejecutar.|Pendiente|
|CP-020|Rechazar precio negativo|1. Abrir formulario. 2. Ingresar precio negativo. 3. Enviar.|Vendedor autenticado.|Django y navegador web.|Precio: -100.|El sistema impide guardar el producto.|Por ejecutar.|Pendiente|
|CP-021|Rechazar stock negativo|1. Abrir formulario de producto. 2. Ingresar stock negativo. 3. Enviar.|Vendedor autenticado.|Django y base de datos de pruebas.|Stock: -5.|El sistema rechaza el stock inválido.|Por ejecutar.|Pendiente|
|CP-022|Registrar producto sin categoría|1. Abrir formulario. 2. Completar los datos. 3. Dejar categoría vacía. 4. Guardar.|Vendedor autenticado.|Django y base de datos de pruebas.|Producto sin categoría; precio: $2.000; stock: 5.|El producto se guarda sin categoría.|Por ejecutar.|Pendiente|
|CP-023|Asignar cinco etiquetas|1. Abrir un producto. 2. Seleccionar cinco etiquetas. 3. Guardar.|Existen cinco etiquetas registradas.|Django y navegador web.|Etiquetas: artesanal, local, decorativo, regalo, reciclado.|El producto se guarda con las cinco etiquetas.|Por ejecutar.|Pendiente|
|CP-024|Rechazar más de cinco etiquetas|1. Seleccionar seis etiquetas. 2. Intentar guardar.|Existen seis etiquetas disponibles.|Django y base de datos de pruebas.|Seis etiquetas diferentes.|El sistema rechaza la asignación y conserva un máximo de cinco etiquetas.|Por ejecutar.|Pendiente|
|CP-025|Editar producto propio|1. Iniciar sesión como vendedor. 2. Abrir un producto propio. 3. Modificar descripción. 4. Guardar.|El vendedor tiene un producto registrado.|Django y navegador web.|Nueva descripción válida.|Se actualiza la descripción del producto.|Por ejecutar.|Pendiente|
|CP-026|Impedir editar producto ajeno|1. Iniciar sesión como vendedor A. 2. Intentar editar un producto del vendedor B mediante su URL.|Existen dos vendedores y productos de ambos.|Django y navegador web.|ID de producto perteneciente al vendedor B.|Se deniega el acceso y no se modifican los datos del otro vendedor.|Por ejecutar.|Pendiente|
|CP-027|Desactivar producto|1. Iniciar sesión como vendedor. 2. Seleccionar un producto activo. 3. Desactivarlo.|Existe un producto activo propio.|Django y navegador web.|Producto de prueba activo.|El producto queda inactivo y no admite nuevas solicitudes.|Por ejecutar.|Pendiente|
|CP-028|Consultar productos propios|1. Iniciar sesión como vendedor. 2. Abrir el panel de productos.|Hay productos de varios vendedores.|Django y navegador web.|Productos del vendedor A y B.|El vendedor A solo administra sus propios productos.|Por ejecutar.|Pendiente|

## 4. Casos de prueba de carrito y solicitudes

|ID|Escenario de Prueba|Pasos de la prueba|Requisitos previos|Entorno|Datos de prueba|Resultados esperados|Resultados reales|Estado de la prueba|
|---|---|---|---|---|---|---|---|---|
|CP-029|Crear carrito|1. Iniciar sesión como comprador. 2. Agregar un producto al carrito.|Comprador autenticado y producto disponible.|Django y navegador web.|Producto con stock: 10; cantidad: 2.|Se crea o recupera el carrito activo y se añade el producto.|Por ejecutar.|Pendiente|
|CP-030|Modificar cantidad del carrito|1. Abrir el carrito. 2. Cambiar la cantidad. 3. Guardar.|El carrito contiene un producto.|Django y navegador web.|Cantidad anterior: 2; nueva cantidad: 3.|La cantidad y el subtotal se actualizan correctamente.|Por ejecutar.|Pendiente|
|CP-031|Eliminar producto del carrito|1. Abrir el carrito. 2. Eliminar una línea.|El carrito contiene productos.|Django y navegador web.|Una línea de producto.|Se elimina la línea y se recalcula el total.|Por ejecutar.|Pendiente|
|CP-032|Solicitar cantidad válida|1. Seleccionar un producto. 2. Ingresar cantidad. 3. Confirmar.|Comprador autenticado y stock suficiente.|Django y base de datos de pruebas.|Stock: 10; cantidad: 3.|Se registra la solicitud y se reserva o descuenta correctamente el stock según la estrategia implementada.|Por ejecutar.|Pendiente|
|CP-033|Solicitar más unidades que el stock|1. Seleccionar producto. 2. Ingresar cantidad superior al stock. 3. Confirmar.|Producto con stock limitado.|Django y base de datos de pruebas.|Stock: 5; cantidad: 6.|Se rechaza la solicitud y el stock no queda negativo.|Por ejecutar.|Pendiente|
|CP-034|Solicitar cantidad cero|1. Seleccionar un producto. 2. Ingresar cantidad cero. 3. Confirmar.|Comprador autenticado.|Django y navegador web.|Cantidad: 0.|Se rechaza la solicitud porque la cantidad debe ser positiva.|Por ejecutar.|Pendiente|
|CP-035|Solicitar cantidad negativa|1. Seleccionar producto. 2. Ingresar una cantidad negativa. 3. Enviar.|Comprador autenticado.|Django y navegador web.|Cantidad: -2.|Se rechaza la solicitud.|Por ejecutar.|Pendiente|
|CP-036|Impedir compra propia|1. Iniciar sesión con una cuenta que posee un producto. 2. Intentar solicitarlo como comprador.|La cuenta corresponde al vendedor del producto.|Django y base de datos de pruebas.|Producto del propio usuario.|El servidor rechaza la solicitud y no modifica el stock.|Por ejecutar.|Pendiente|
|CP-037|Impedir solicitudes duplicadas pendientes|1. Crear una solicitud pendiente. 2. Intentar crear otra para el mismo producto.|Comprador con una solicitud pendiente existente.|Django y base de datos de pruebas.|Mismo comprador y producto.|Se impide la segunda solicitud pendiente.|Por ejecutar.|Pendiente|
|CP-038|Impedir solicitud de producto agotado|1. Seleccionar un producto con stock cero. 2. Intentar solicitarlo.|Producto agotado.|Django y navegador web.|Stock: 0; cantidad: 1.|Se rechaza la solicitud.|Por ejecutar.|Pendiente|
|CP-039|Comprar a varios vendedores|1. Agregar al carrito productos de dos vendedores. 2. Confirmar la compra.|Productos activos y stock suficiente en ambos vendedores.|Django y base de datos de pruebas.|Producto A: $3.000; producto B: $5.000; cantidad: 1 de cada uno.|Se generan las solicitudes correspondientes a ambos vendedores y se conservan los precios unitarios.|Por ejecutar.|Pendiente|
|CP-040|Impedir compra de producto inactivo|1. Seleccionar un producto inactivo. 2. Intentar confirmar una solicitud.|Producto inactivo.|Django y base de datos de pruebas.|Producto con estado inactivo.|Se rechaza la solicitud incluso si se envía directamente al servidor.|Por ejecutar.|Pendiente|

## 5. Casos de prueba de estados, pedidos y permisos

|ID|Escenario de Prueba|Pasos de la prueba|Requisitos previos|Entorno|Datos de prueba|Resultados esperados|Resultados reales|Estado de la prueba|
|---|---|---|---|---|---|---|---|---|
|CP-041|Consultar solicitudes recibidas|1. Iniciar sesión como vendedor. 2. Abrir la sección de solicitudes.|Hay solicitudes de varios vendedores.|Django y navegador web.|Solicitudes asociadas a vendedores A y B.|Solo aparecen las solicitudes correspondientes a los productos del vendedor autenticado.|Por ejecutar.|Pendiente|
|CP-042|Aceptar solicitud pendiente|1. Iniciar sesión como vendedor responsable. 2. Abrir solicitud pendiente. 3. Aceptarla.|Solicitud pendiente válida.|Django y base de datos de pruebas.|Solicitud con cantidad: 2.|El estado cambia a aceptado y la reserva de stock se confirma una sola vez.|Por ejecutar.|Pendiente|
|CP-043|Rechazar solicitud pendiente|1. Iniciar sesión como vendedor responsable. 2. Abrir solicitud. 3. Rechazarla.|Solicitud pendiente válida.|Django y base de datos de pruebas.|Solicitud con stock previamente reservado.|El estado cambia a rechazado y se libera el stock reservado.|Por ejecutar.|Pendiente|
|CP-044|Impedir respuesta de vendedor ajeno|1. Iniciar sesión como vendedor A. 2. Intentar aceptar una solicitud del vendedor B.|Solicitud pendiente de otro vendedor.|Django y navegador web.|ID de solicitud ajena.|Se deniega la operación y el estado permanece pendiente.|Por ejecutar.|Pendiente|
|CP-045|Cancelar solicitud pendiente propia|1. Iniciar sesión como comprador. 2. Abrir solicitud pendiente. 3. Cancelarla.|El comprador posee una solicitud pendiente.|Django y base de datos de pruebas.|Solicitud pendiente con cantidad: 2.|El estado cambia a cancelado y se libera la reserva correspondiente.|Por ejecutar.|Pendiente|
|CP-046|Impedir cancelar solicitud aceptada|1. Iniciar sesión como comprador. 2. Abrir solicitud aceptada. 3. Intentar cancelarla.|Solicitud en estado aceptado.|Django y navegador web.|Solicitud aceptada.|Se rechaza la cancelación y no se modifica el stock.|Por ejecutar.|Pendiente|
|CP-047|Impedir cancelar solicitud ajena|1. Iniciar sesión como comprador A. 2. Intentar cancelar una solicitud del comprador B.|Existe una solicitud ajena.|Django y navegador web.|ID de solicitud del comprador B.|Se deniega la operación.|Por ejecutar.|Pendiente|
|CP-048|Consultar historial propio|1. Iniciar sesión como comprador. 2. Abrir el historial de pedidos.|Existen pedidos de varios compradores.|Django y navegador web.|Pedidos de compradores A y B.|Solo se muestran los pedidos del comprador autenticado.|Por ejecutar.|Pendiente|
|CP-049|Verificar transiciones inválidas|1. Aceptar una solicitud. 2. Intentar rechazarla posteriormente.|Solicitud ya aceptada.|Django y base de datos de pruebas.|Solicitud aceptada.|Se impide cambiarla a rechazada mediante una transición no permitida.|Por ejecutar.|Pendiente|
|CP-050|Verificar actualización única del stock|1. Reservar unidades. 2. Cancelar o rechazar la solicitud. 3. Repetir la operación de liberación.|Solicitud con stock reservado.|Django y base de datos de pruebas.|Stock inicial: 10; reserva: 3.|La liberación se aplica una sola vez; el stock final es 10 y no 13.|Por ejecutar.|Pendiente|

## 6. Casos de prueba de órdenes y pagos

|ID|Escenario de Prueba|Pasos de la prueba|Requisitos previos|Entorno|Datos de prueba|Resultados esperados|Resultados reales|Estado de la prueba|
|---|---|---|---|---|---|---|---|---|
|CP-051|Generar orden de compra|1. Confirmar una compra válida. 2. Consultar las órdenes registradas.|Compra confirmada según las reglas del sistema.|Django y base de datos de pruebas.|Comprador con dos productos confirmados.|Se registra una orden vinculada al comprador.|Por ejecutar.|Pendiente|
|CP-052|Calcular subtotales y total|1. Generar una orden con varios productos. 2. Revisar las líneas y el total.|Orden con detalles registrados.|Django y base de datos de pruebas.|Producto A: 2 × $3.000; producto B: 1 × $5.000.|Subtotales: $6.000 y $5.000; total: $11.000.|Por ejecutar.|Pendiente|
|CP-053|Conservar precio histórico|1. Crear una orden. 2. Cambiar el precio del producto en el catálogo. 3. Consultar la orden anterior.|Orden creada y producto editable.|Django y base de datos de pruebas.|Precio inicial: $3.000; nuevo precio: $4.000.|La orden mantiene el precio unitario original de $3.000.|Por ejecutar.|Pendiente|
|CP-054|Seleccionar método de pago|1. Abrir el proceso de pago. 2. Seleccionar un método habilitado. 3. Confirmar.|Existe un método de pago activo.|Django y entorno de pruebas.|Método de pago ficticio habilitado.|El método seleccionado queda asociado a la orden.|Por ejecutar.|Pendiente|
|CP-055|Registrar pago aprobado|1. Ejecutar un pago en entorno de pruebas. 2. Recibir respuesta de aprobación. 3. Consultar el pago.|Proveedor de pago de pruebas configurado.|Django y sandbox del proveedor.|Orden de $11.000; referencia ficticia.|Se registra el pago con monto, referencia y estado aprobado, de acuerdo con la respuesta verificada.|Por ejecutar.|Pendiente|
|CP-056|Registrar pago rechazado|1. Simular un pago rechazado. 2. Consultar el estado.|Proveedor o simulador de pruebas configurado.|Django y entorno de pruebas.|Orden de prueba con resultado rechazado.|Se registra el rechazo y no se marca el pago como aprobado.|Por ejecutar.|Pendiente|
|CP-057|Registrar transacción de pago|1. Procesar un intento de pago. 2. Consultar las transacciones asociadas.|Existe un pago de prueba.|Django y base de datos de pruebas.|Código de referencia ficticio.|Se registra la referencia, fecha, resultado y estado de la transacción.|Por ejecutar.|Pendiente|
|CP-058|Impedir acceso a pago ajeno|1. Iniciar sesión como comprador A. 2. Intentar consultar el detalle privado del pago del comprador B.|Existen pagos de ambos compradores.|Django y navegador web.|Identificador del pago ajeno.|El servidor deniega el acceso a los datos privados del otro comprador.|Por ejecutar.|Pendiente|
|CP-059|Verificar datos sensibles de pago|1. Ejecutar un pago de prueba. 2. Revisar los datos persistidos y los registros de la aplicación.|Integración de prueba configurada.|Django y base de datos de pruebas.|Token ficticio emitido por el proveedor.|No se almacenan números completos de tarjetas ni credenciales bancarias sensibles en los modelos o registros.|Por ejecutar.|Pendiente|
|CP-060|Impedir duplicación del procesamiento de pago|1. Enviar dos veces la misma solicitud de confirmación. 2. Consultar los pagos y transacciones.|Orden de prueba y mecanismo de idempotencia configurado.|Django y sandbox del proveedor.|Misma clave de idempotencia y referencia de orden.|No se genera un cobro duplicado para la misma operación.|Por ejecutar.|Pendiente|

## 7. Casos de prueba de seguridad e integridad

| ID     | Escenario de Prueba                              | Pasos de la prueba                                                                                                           | Requisitos previos                                        | Entorno                                                        | Datos de prueba                                   | Resultados esperados                                                                                                                                       | Resultados reales | Estado de la prueba |
| ------ | ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | ------------------- |
| CP-061 | Acceder a una página privada sin sesión          | 1. Cerrar sesión. 2. Abrir directamente una URL privada.                                                                     | Existe una página restringida.                            | Django y navegador web.                                        | Usuario anónimo.                                  | El acceso se redirige al inicio de sesión o devuelve una respuesta de acceso denegado.                                                                     | Por ejecutar.     | Pendiente           |
| CP-062 | Impedir modificación mediante petición directa   | 1. Iniciar sesión como usuario sin permisos. 2. Enviar una petición HTTP directa para modificar un producto ajeno.           | Existen productos de otros vendedores.                    | Django y cliente HTTP de pruebas.                              | ID ajeno y datos de modificación.                 | El servidor deniega la operación, aunque no se use la interfaz web.                                                                                        | Por ejecutar.     | Pendiente           |
| CP-063 | Verificar integridad del precio en base de datos | 1. Intentar guardar directamente un producto con precio cero. 2. Comprobar la respuesta de la base de datos.                 | Restricción de precio configurada.                        | Django y base de datos de pruebas.                             | Precio: 0.                                        | La restricción de base de datos impide guardar el registro inválido.                                                                                       | Por ejecutar.     | Pendiente           |
| CP-064 | Verificar integridad del stock en base de datos  | 1. Intentar actualizar directamente el stock a un valor negativo. 2. Consultar el registro.                                  | Restricción de stock configurada.                         | Django y base de datos de pruebas.                             | Stock: -1.                                        | La base de datos rechaza el valor negativo.                                                                                                                | Por ejecutar.     | Pendiente           |
| CP-065 | Verificar operaciones simultáneas de stock       | 1. Simular dos compradores que solicitan simultáneamente las últimas unidades. 2. Consultar las solicitudes y el inventario. | Producto con stock limitado y transacciones configuradas. | Django y base de datos compatible con pruebas de concurrencia. | Stock: 3; dos solicitudes de 2 unidades cada una. | Como máximo una solicitud puede reservar dos unidades; la otra debe rechazarse o ajustarse conforme a las reglas definidas. El stock nunca queda negativo. | Por ejecutar.     | Pendiente           |
|        |                                                  |                                                                                                                              |                                                           |                                                                |                                                   |                                                                                                                                                            |                   |                     |

## 8. Resumen de cobertura

Casos de prueba

# 65

Identificados del CP-001 al CP-065

Estado inicial

# 65

Pendientes de ejecución

Los casos cubren catálogo, usuarios, productos, carrito, solicitudes, permisos, inventario, órdenes y pagos. Los resultados reales deben completarse después de ejecutar las pruebas.

## 9. Recomendaciones para ejecutar las pruebas

1. Ejecutar primero los casos de portada, catálogo y autenticación.
    
2. Continuar con la creación y administración de productos.
    
3. Probar las reglas negativas, especialmente precios, stock, duplicados y permisos.
    
4. Verificar las transiciones de estado y las operaciones de reserva y liberación del inventario.
    
5. Ejecutar los casos de órdenes y pagos únicamente cuando esos módulos estén implementados.
    
6. Registrar el resultado real, la evidencia del error y el estado final de cada caso.
    

Importante: los 65 casos están definidos, pero todavía no se han ejecutado contra la aplicación. Por eso, los resultados reales aparecen como «Por ejecutar» y el estado se mantiene en «Pendiente».
