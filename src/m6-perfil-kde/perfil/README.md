# Perfil KDE do P4UOS (M6)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../m1-configuracao/README.md) · [M2 — Instalador](../../m2-instalador/README.md) · [M3 — Loja](../../m3-loja/README.md) · [M4 — Atualizador](../../m4-atualizador/README.md) · [M5 — Guardião](../../m5-guardiao/README.md) · [M6 — Perfil KDE](../README.md) · [M7 — Linux invisível](../../m7-linux/README.md) · [M8 — Wine invisível](../../m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../../../docs/circuitos/README.md).

Desktop limpo: barra embaixo, Iniciar, relógio, poucos ícones, papel de
parede roxo próprio. O perfil é configuração versionada, nunca fork do KDE.
No MVP "liga e entra" o perfil entra como arquivos de configuração do
usuário de demonstração; o KDE vem dos pacotes oficiais da base.

```mermaid
flowchart LR
    N0["Perfil versionado"] --> N1["KDE dos pacotes oficiais"]
    N1 --> N2["Desktop limpo"]
    N2 --> N3["Pessoa personaliza depois"]
```
