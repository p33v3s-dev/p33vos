# Perfil KDE do P33VOS (M6)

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

## Identidade visual original do perfil (D40/RF-79)

**Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).

```mermaid
flowchart LR
    C["Conceito visual<br/>tela por tela"] --> A{"Criador<br/>aprovou?"}
    A -->|"não"| C
    A -->|"sim"| T["Tema nosso sobre<br/>KDE oficial Wayland"]
    T --> R["Captura real<br/>comparada ao conceito"]
    R --> P{"Veredito do<br/>criador?"}
    P -->|"ajustar"| C
    P -->|"publicar"| F["Entrega com<br/>identidade própria"]
```
