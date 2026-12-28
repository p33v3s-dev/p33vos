# M1 · Camada de configuração

Responsabilidade: ajustes declarativos sobre a base oficial, idempotentes. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/01-boot-e-login.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Inclui a política de contas do usuário comum (D19): elevação curta só da ação e `root` trancado; circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Ajustes declarativos"] --> N1["Base oficial configurada"]
    N1 --> N2["Contas e elevação curta"]
    N2 --> N3["Root trancado"]
```
