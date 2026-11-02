```mermaid
---
title: Flujo de navegación
---
flowchart TD
    A[Home(404, 500)] --> B{"Esta autenticado?"}
    B -->|No| C{"Seguir como invitado o comprador"}
    C -->|Invitado| ["Lista Producto por categoria(Exito, error)"]
    C -->|Invitado| ["Detalle producto(Existe, agotado, Inactivo)"]
    C -->|Comprador| [""]
```