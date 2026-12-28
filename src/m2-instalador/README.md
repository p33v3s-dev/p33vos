# M2 · Instalador gráfico

Responsabilidade: telas guiadas que instalam a base oficial e depois a camada. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/02-instalador.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Cria a conta única comum do usuário (D19), com `root` trancado; circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Telas guiadas"] --> N1["Motor oficial instala"]
    N1 --> N2["Conta única criada"]
    N2 --> N3["Camada aplicada"]
```
