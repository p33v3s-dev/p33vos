# Como contribuir

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Programas](../src/m3-programas/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** quem quiser ajudar encontra aqui o caminho curto: ler, propor, testar e nunca quebrar o que já funciona.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Projeto de aprendizagem. Leia `AGENTS.md` e as etapas 4–7 antes. Branches curtas, Conventional Commits, documentação junto, mudança complexa pelos degraus D24 (camada → módulo separado → contribuir ao fabricante → remendo mínimo isolado inevitável); bootloader amigável D25 em fork suave.

```mermaid
flowchart LR
    N0["Ler AGENTS e etapas 4–7"] --> N1["Branch curta"]
    N1 --> N2["Código + documentação + diagrama"]
    N2 --> N3["Revisão e aprovação"]
```
