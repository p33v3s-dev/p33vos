# Segurança

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Programas](../src/m3-programas/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** achou um problema de segurança? Aqui está como avisar sem expor ninguém.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Base oficial do fork suave (D24); correção oficial nunca fica retida por peça nossa; nossa camada nunca fura a home isolada. Achou problema de segurança? Abra issue sem dados pessoais nem credenciais.

```mermaid
flowchart LR
    N0["Achou problema"] --> N1["Issue sem dados pessoais"]
    N1 --> N2["Correção na camada"]
    N2 --> N3["Base oficial do fork suave"]
```
