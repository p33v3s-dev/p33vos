# M5 · Guardião da home isolada

Responsabilidade: criar, isolar, sincronizar e aposentar homes isoladas. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/03-home-isolada-guardiao.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Home oficial, cofre"] --> N1["Guardião"]
    N1 --> N2["Caixa sem o sensível"]
    N2 --> N3["Sincronização aprovada"]
```
