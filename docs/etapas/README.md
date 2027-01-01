# docs/etapas — as 7 etapas escritas

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o projeto anda em etapas, uma de cada vez, para nenhuma decisão nascer no escuro.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

1 ideia · 2 pesquisa · 3 requisitos · 4 conceitual (**versão atual aprovada em 2027-01-01, D48 — só o conceitual; criação ainda não, etapas 5–7 esperando “pode” separado**) · 5 lógico · 6 físico · 7 planejamento. Ler em ordem; cada etapa alimenta a seguinte. Premissas conferidas nas fontes oficiais em 2026-12-29 (D-22/D23): base por **pkgbase** como caminho principal e desktop em **sessão Wayland**; fork suave (sistema derivado) com atualizações oficiais (D-23/D24) — varrido nas 7 etapas. Só criar o sistema depois que estiver tudo redondo e aprovado pelo criador.

```mermaid
flowchart LR
    N0["1 Ideia"] --> N1["2 Pesquisa"]
    N1 --> N2["3 Requisitos"]
    N2 --> N3["4 Conceitual"]
    N3 --> N4["5 Lógico"]
    N4 --> N5["6 Físico"]
    N5 --> N6["7 Planejamento e aprovação"]
```
