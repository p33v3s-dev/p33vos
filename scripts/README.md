# scripts — automação

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Programas](../src/m3-programas/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** os robôs do projeto: conferir tudo e gerar a ISO, sempre comentados em português.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Build da ISO, conferências e provas. Todo script comentado passo a passo em português: o que faz, por quê e o que quebra se faltar um passo.

```mermaid
flowchart LR
    N0["Script comentado"] --> N1["Conferência ou build"]
    N1 --> N2["Prova registrada"]
    N2 --> N3["Falha alto se algo não bater"]
```

Conferidor valida D24/D25, links, mapa, diagramas/referências M1–M8 e artes atuais.
