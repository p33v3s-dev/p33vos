# tests — testes

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Loja](../src/m3-loja/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Wine invisível](../src/m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../docs/circuitos/README.md).

Pirâmide: unitários, integração e ponta a ponta (boot no QEMU). Cada requisito com teste correspondente; rastreabilidade requisito→teste.

```mermaid
flowchart TB
    U["Unitários<br/>peças nossas"] --> I["Integração<br/>módulos conversando"]
    I --> E["Ponta a ponta na ISO<br/>como o usuário vive"]
    E --> C["Teste do criador<br/>painel e pode publicar"]
```

Qualidade, riscos, suporte, releases e rastreabilidade do projeto inteiro: [governança e qualidade](../docs/governanca-e-qualidade/qualidade-e-testes.md).
