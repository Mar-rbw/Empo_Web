
```mermaid
---
title: State Usuario
---
stateDiagram-v2

```

```mermaid
---
title: State Producto
---
stateDiagram-v2
    state Producto {
        [*] --> Producto disponible para comprar, con stock mayor que cero.
        Activo --> Agotado : Stock igual a cero
        Activo --> Inactivo : Retirado temporalmente por el vendedor
    }
```


```mermaid
---
title: State Solicitud
---
stateDiagram-v2
  state Solicitud {
    Pendiente --> Acepta : El vendedor propietario del producto puede aceptar la solicitud(Producto es vendido, descuenta del stock despues de la paga y se agrega el cargo a total)
    Pendiente --> Rechaza : El vendedor propietario del producto rechazo la solicitud(Producto no es vendido, no descuenta del stock ni agrega cargo a total)
    Pendiente --> Cancela : El comprador puede cancelar mientras esté pendiente.
  }
```


```mermaid
---
title: State Metodo_Pago
---
stateDiagram-v2
    [*] --> Still
    Still --> [*]
    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]
```


```mermaid
---
title: State Pasarela_Pago
---
stateDiagram-v2
    [*] --> Still
    Still --> [*]
    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]
```

```mermaid
---
title: State Pasarela_Pago
---
stateDiagram-v2
    [*] --> Still
    Still --> [*]
    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]
```

```mermaid
---
title: State Carrito_Compra
---
stateDiagram-v2
    state Carrito_Compra{
        Activo --> Abandonado : Puede utilizarse para carritos que el usuario deja de utilizar despues de 7 días.
        Activo --> Convertido : Se completó correctamente la conversión del carrito en una orden al quedar creada. Debe ser eliminada, en un producción se sugiere moverlo a una base de datos de historicos.
    }
```

```mermaid
---
title: State Orden_Compra
---
stateDiagram-v2
    state Orden_Compra{
        Procesando --> Pendiente
        Procesando --> Cancelada
        Pendieniente --> Cancelada
        Procesando --> Pagada
        Pagada --> Reembolsada
    }
```

```mermaid
---
title: State Detalle_Orden
---
stateDiagram-v2
    state Detalle_Orden {
        Pendiente --> Cancelada
        Pendiente --> Confirmado
        Preparando --> Enviado
        Enviado --> Entregado
    }
```

```mermaid
---
title: State Pago
---
stateDiagram-v2
    [*] --> Still
    Still --> [*]
    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]
```

```mermaid
---
title: State Transaccion_Pago
---
stateDiagram-v2
    [*] --> Still
    Still --> [*]
    Still --> Moving
    Moving --> Still
    Moving --> Crash
    Crash --> [*]
```