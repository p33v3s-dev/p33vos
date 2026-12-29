# M3 · Loja

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Loja](README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Wine invisível](../m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

Responsabilidade: instalar/remover com um clique pelos canais oficiais — o mesmo `pkg` que, por **pkgbase**, instala e atualiza a própria base (D23); a loja nunca mostra nome técnico de pacote como informação principal. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/05-atualizacao.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Buscar programa"] --> N1["Lista honesta"]
    N1 --> N2["Instalar com um clique"]
    N2 --> N3["Guardião cria isolamento"]
```

Loja nunca segura correção oficial nem instala peça que vire fork silencioso (D24).
