Con este documento oficial de la evaluación, hay que ajustar el proyecto Empo_DB_1 para que cumpla exactamente con el MVP que evaluará el docente. La diferencia principal es que el alcance obligatorio contempla cuatro entidades principales, más la tabla intermedia de etiquetas y los usuarios, no todo el sistema de carrito, órdenes y pagos que habíamos considerado antes.
## 1. Modelo de datos definitivo para la evaluación
Las entidades que debes implementar son:

| Entidad | Campos principales | Relaciones |
| --- | --- |--- |
|Usuario|Datos personales, correo y contraseña gestionada por Django|Un usuario puede publicar productos y crear solicitudes|
|Producto|Nombre, descripción, precio, stock, estado y fecha de publicación|Pertenece a un vendedor; puede tener una categoría y varias etiquetas|
|Categoria|Nombre|Puede clasificar varios productos|
|Etiqueta|Nombre|Puede asociarse a varios productos|
|EtiquetaProducto|Producto y etiqueta|Tabla intermedia muchos a muchos|
|Solicitud|Producto, comprador, cantidad, fecha y estado|Une un comprador con un producto de otro vendedor|

El carrito, las órdenes de compra, los métodos de pago y las transacciones no son necesarios para aprobar los quince requisitos indicados. Te recomiendo dejarlos fuera del MVP para concentrarte en lo que se evaluará.    
## 2. Plan de implementación según los cinco hitos
### Hito 1 — Modelo y datos

Prioridad inicial

- Conectar Django con MySQL.    
- Crear modelos, relaciones y migraciones.
- Configurar Django Admin con filtros, búsquedas y listados.
- Cargar al menos 3 usuarios, 10 productos, 3 categorías, 5 etiquetas y 5 solicitudes.

### Hito 2 — Páginas públicas
- Portada con cuatro productos recientes y tres contadores.  
- Catálogo con búsqueda en dos campos, filtro por categoría y paginación de cinco productos. 
- Detalle con vendedor, categoría y etiquetas. 
- Uso de `select_related()` y `prefetch_related()` para evitar consultas innecesarias.  
    
### Hito 3 — Cuentas y CRUD
- Registro con correo único.        
- Inicio y cierre de sesión.
- Mi cuenta y cambio de contraseña.
- Formularios propios para crear, editar y eliminar productos.
- Validaciones, confirmaciones y mensajes de resultado.
### Hito 4 — Seguridad, categorías y etiquetas
- Solo el dueño puede editar o eliminar sus productos.
- Página «Mis registros».
- Selección de categoría y etiquetas.
- Creación de categorías desde el sitio.
- Definición de qué sucede con los productos al eliminar una categoría.
### Hito 5 — Solicitudes y cierre
- Crear solicitudes de productos ajenos.
- Evitar duplicados pendientes y validar stock.
- «Mis solicitudes» y cancelación de solicitudes pendientes.
- «Solicitudes recibidas» para aceptar o rechazar.
- Verificar los quince requisitos.
## 3. Datos mínimos que exige el docente
    
Los datos de prueba deben alcanzar, como mínimo, estas cantidades:
    
| Tabla       | Cantidad mínima |
| ----------- | --------------- |
| Usuarios    | 3               |
| Productos   | 10              |
| Categorías  | 3               |
| Etiquetas   | 5               |
| Solicitudes | 5               |

Conviene que las cinco solicitudes incluyan estados diferentes: pendientes, aceptadas y rechazadas, además de una pendiente que puedas cancelar durante la demostración.

## 4. Decisiones técnicas recomendadas
- Contraseñas: utilizar el sistema de autenticación de Django.

- Categoría opcional: definir la clave foránea con `null=True` y `blank=True`.

- Etiquetas: limitar a cinco por producto mediante validación propia.

- Eliminación de categorías: usar `on_delete=models.SET_NULL`, para conservar los productos sin categoría.

- Solicitudes: relacionar `Producto` con el usuario comprador; el vendedor responsable se obtiene a través del producto.

- Permisos: verificar el dueño en las vistas del servidor, no solo ocultar botones en las plantillas.

- Stock: validar las cantidades al crear la solicitud y definir una política coherente de reserva y liberación al aceptar, rechazar o cancelar.
 ## 5. ¿Cómo seguimos?

Para avanzar de forma ordenada, lo mejor es empezar por el Hito 1, porque es la base del resto de la evaluación.

Puedo prepararte el código de los modelos, la configuración MySQL, las migraciones, el panel de administración y los datos mínimos de prueba, ajustados a los requisitos oficiales que acabas de compartir.