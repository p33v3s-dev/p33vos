# docs — documentação

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Programas](../src/m3-programas/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](circuitos/README.md).

> [!TIP]
> **Em uma frase:** esta é a porta de entrada da documentação: simples primeiro, profundo logo depois.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

![Circuito completo do P33VOS](../assets/conceito/circuito-completo-v6.png)

Documentação por tipo: `etapas/` (metodologia 1–7), `conceito/` (home isolada), `circuitos/` (parte dedicada de circuitos, um documento por circuito), `arquitetura/` (modelo de fork suave (sistema derivado) e apontamento), `governanca-e-qualidade/` (riscos, qualidade, segurança, acessibilidade, suporte, releases, rastreabilidade), `manual/` (manual para leigo), `entregas/` (prova/guia por entrega) e `mapa-do-projeto.md` (cada pasta e arquivo). Raiz limpa, README espelhando as pastas. Comece pelo [manual](manual/README.md) para ler em linguagem simples.

```mermaid
flowchart LR
    N0["Manual para leigo"] --> N1["Etapas 1–7"]
    N1 --> N2["Circuitos 00–09"]
    N2 --> N3["Mapa completo"]
    N1 --> N4["Governança e qualidade"]
    N1 --> N5["Arquitetura: sistema próprio<br/>atualizações oficiais"]
```
