# Circuitos lógicos do P33VOS — apontamento

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** este é o apontamento antigo; os circuitos vivos moram na parte dedicada de circuitos.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Este documento virou a **parte dedicada de circuitos** do projeto,
> a pedido do criador em 2026-12-28: cada circuito ganhou documento
> próprio em [`docs/circuitos/`](../circuitos/README.md), com diagrama
> Mermaid, passo a passo, contratos, falhas e rastreabilidade.
> Este caminho antigo fica mantido como apontamento, para nenhum link
> quebrar; o conteúdo foi migrado e expandido, nada se perdeu.

- [Índice de circuitos](../circuitos/README.md)
- [00 — Circuito geral](../circuitos/00-circuito-geral.md)
- [01 — Boot e login](../circuitos/01-boot-e-login.md)
- [02 — Instalador](../circuitos/02-instalador.md)
- [03 — Home isolada / Guardião](../circuitos/03-home-isolada-guardiao.md)
- [04 — Sincronização](../circuitos/04-sincronizacao.md)
- [05 — Atualização](../circuitos/05-atualizacao.md)
- [06 — Linux](../circuitos/06-linux.md)
- [07 — Contratos e fronteiras](../circuitos/07-contratos-e-fronteiras.md)
- [08 — programas .exe/.msi (compatibilidade isolada)](../circuitos/08-compatibilidade.md)
- [09 — Contas e segurança](../circuitos/09-contas-e-seguranca.md)

```mermaid
flowchart LR
    N0["Caminho antigo"] --> N1["Apontamento"]
    N1 --> N2["Índice de circuitos"]
    N2 --> N3["Circuitos 00–09"]
```

Modelo em fork suave em `modelo-sistema-proprio.md`; bootloader amigável detalhado no circuito 01.
