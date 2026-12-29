# src — código da nossa camada (por módulo)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](m1-configuracao/README.md) · [M2 — Instalador](m2-instalador/README.md) · [M3 — Programas](m3-programas/README.md) · [M4 — Atualizador](m4-atualizador/README.md) · [M5 — Guardião](m5-guardiao/README.md) · [M6 — Perfil KDE](m6-perfil-kde/README.md) · [M7 — Linux invisível](m7-linux/README.md) · [M8 — Compatibilidade isolada](m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** aqui mora a nossa camada, dividida nos módulos M1 a M8, cada um com um trabalho só.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Um módulo por pasta, espelhando a etapa 5: M1 configuração · M2 instalador (base por **pkgbase**) · M3 programas de fábrica · M4 atualizador (**pkgbase** + ponto de volta ZFS) · M5 Guardião · M6 perfil KDE (**sessão Wayland**, SDDM sob KWin Wayland) · M7 Linux · M8 programas .exe/.msi (compatibilidade isolada em **Wayland direto por padrão** (Xwayland automático só se o programa exigir)). Código comentado didaticamente em português. Kernel/bootloader oficiais nunca entram aqui.

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Camada de configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](m1-configuracao/README.md) | [01 boot e login](../docs/circuitos/01-boot-e-login.md) · [09 contas](../docs/circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador gráfico** | telas guiadas que instalam o sistema (base por **pkgbase**, método recomendado) e criam a conta única comum | [`src/m2-instalador/`](m2-instalador/README.md) | [02 instalador](../docs/circuitos/02-instalador.md) |
| **M3** | **Programas de fábrica** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](m3-programas/README.md) | [05 atualização](../docs/circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar com um clique pelo **pkgbase**, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](m4-atualizador/README.md) | [05 atualização](../docs/circuitos/05-atualizacao.md) |
| **M5** | **Guardião da home isolada** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](m5-guardiao/README.md) | [03 home isolada](../docs/circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../docs/circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE (desktop e login)** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](m6-perfil-kde/README.md) | [01 boot e login](../docs/circuitos/01-boot-e-login.md) · [09 contas](../docs/circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux por VM invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](m7-linux/README.md) | [06 Linux](../docs/circuitos/06-linux.md) |
| **M8** | **Programas .exe/.msi por compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](m8-compatibilidade/README.md) | [08 compatibilidade](../docs/circuitos/08-compatibilidade.md) |


```mermaid
flowchart TB
    M1["M1 Configuração e contas"] --> B["Base oficial do fork suave"]
    M2["M2 Instalador · pkgbase"] --> M1
    M3["M3 Programas"] --> M5["M5 Guardião"]
    M4["M4 Atualizador · pkgbase"] --> M1
    M6["M6 KDE Wayland e elevação"] --> M5
    M7["M7 Linux invisível"] --> M5
    M8["M8 compatibilidade isolada · Wayland direto<br/>Xwayland automático se exigir"] --> M5
```
