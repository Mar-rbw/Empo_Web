Diagrama de interesados

```mermaid
flowchart TB
    A(["👤Administrador"])
    Administrador -. "Gestiona" .-> A

    subgraph Administrador["Modulo Administración"]
        C(["👤Comprador"])
        VE(["👤Vendedor"])
        VI(["👤Visitante"])
        
    
        C -. "Hereda características de" .-> VI
        VE -. "Hereda características de" .-> VI
    end

    classDef actor fill:#fff stroke:#4676A9,color:#030302
    class C,VE,VI,A actor
```

