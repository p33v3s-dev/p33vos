# Perfil KDE do P4UOS (M6)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../m1-configuracao/README.md) · [M2 — Instalador](../../m2-instalador/README.md) · [M3 — Programas](../../m3-programas/README.md) · [M4 — Atualizador](../../m4-atualizador/README.md) · [M5 — Guardião](../../m5-guardiao/README.md) · [M6 — Perfil KDE](../README.md) · [M7 — Linux invisível](../../m7-linux/README.md) · [M8 — Compatibilidade isolada](../../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** os arquivos do perfil visual do desktop, guardados de forma organizada e replicável.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Desktop limpo em **sessão Wayland** (Plasma 6.8.4; login SDDM sob KWin
Wayland — D23/RF-68): barra embaixo, menu de programas, relógio, poucos ícones,
papel de parede roxo próprio. O perfil é configuração versionada, nunca
fork do KDE, e nunca promete sessão X11.
No MVP "liga e entra" o perfil entra como arquivos de configuração do
usuário de demonstração; o KDE vem dos pacotes oficiais da base.

```mermaid
flowchart LR
    N0["Perfil versionado"] --> N1["KDE 6.8.4 dos pacotes oficiais"]
    N1["KDE 6.8.4 dos pacotes oficiais"] --> N2["Desktop limpo Wayland"]
    N2 --> N3["Pessoa personaliza depois"]
```

Login recebe passagem limpa do bootloader amigável, sem texto técnico (D25).
