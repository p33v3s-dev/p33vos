# docs/conceito — conceito em detalhe

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** aqui ficam os conceitos que explicam a alma do sistema em linguagem simples.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

![Circuito da home isolada](../../assets/conceito/conceito-home-isolada.png)

`home-isolada.md`: o desenho completo da home isolada (ciclo de vida, cópia sem o sensível, ameaças, requisitos e testes). Resumo na etapa 4.

```mermaid
flowchart LR
    N0["Home oficial, cofre"] --> N1["Guardião"]
    N1 --> N2["Caixa de cada programa"]
    N2 --> N3["Sincronização aprovada"]
```

Conceito segue D24/D25: fork suave (sistema derivado) e bootloader amigável sobre o oficial.
