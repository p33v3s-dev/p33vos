# M6 · Perfil KDE

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Loja](../m3-loja/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Wine invisível](../m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

Responsabilidade: desktop limpo: barra, Iniciar, relógio, poucos ícones. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/01-boot-e-login.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Login da conta única comum e janela de elevação com frase simples (D19); circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Login conta única"] --> N1["Desktop limpo"]
    N1 --> N2["Dois cliques"]
    N2 --> N3["Elevação só da ação"]
```
