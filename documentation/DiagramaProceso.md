```mermaid
---
title: Compra de producto 
---

flowchart TB
    A[Comprador crea Solicitud] --> B[Estado:Pendiente]
    B --> C[Decisión del vendedor]
    B -->|Comprador Cancela| D[Estado: Cancelada]
    C --> |Rechaza| E[Estado: Rechazada]
    C --> |Acepta| F[Estado:Aceptada]
    F --> G[Incorporar a la compra]
    G --> H[DETALLE_ORDEN]
    H --> I[PAGO]
    I --> J[TRANSACCION_PAGO]


    classDef actor fill:#fff stroke:#4676A9,color:#FFF
    class A,B,C,D,E,F,G,H,I,J actor
```