# docs/arquitetura — arquitetura

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** aqui está como as peças se encaixam sem virar uma bagunça impossível de manter.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

![Circuito completo do P33VOS](../../assets/conceito/circuito-completo-v6.png)

A visão de circuitos ganhou **parte dedicada** em
[`docs/circuitos/`](../circuitos/README.md) (um documento por circuito:
geral, boot/login, instalador, home isolada/Guardião, sincronização,
atualização, Linux, contratos/fronteiras, programas .exe/.msi e contas/segurança). `circuitos-logicos.md` fica
como apontamento para o caminho antigo. A etapa 5 é o documento-mãe.

**Fork suave (sistema derivado) com suporte oficial (D24):**
[`modelo-sistema-proprio.md`](modelo-sistema-proprio.md) — mudanças complexas
na camada **M1 — Configuração** a **M8 — Compatibilidade isolada** ou em módulos
separados nas portas oficiais do kernel; remendo mínimo isolado só quando
inevitável; correção oficial trocando a base, com teste automático e
publicação só verde, em fork suave, nunca fork divergente nem suporte eterno.

```mermaid
flowchart LR
    N0["Etapa 5, documento-mãe"] --> N1["Circuitos dedicados"]
    N0 --> N4["Modelo de fork suave (sistema derivado)<br/>atualizações oficiais"]
    N1 --> N2["Um documento por circuito"]
    N2 --> N3["Diagrama e rastreabilidade"]
```
