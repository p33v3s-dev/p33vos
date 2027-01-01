# Etapa 4 — Projeto conceitual

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o centro do projeto: o que o P33VOS é, para quem é e o que ele promete — e o que não promete.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Governança e qualidade (D22/RF-66):** riscos, testes/portões, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção, versionamento/releases/rollback e rastreabilidade completa em [`docs/governanca-e-qualidade/`](../governanca-e-qualidade/README.md) — padrão de grande empresa, nada inventado, limite honesto declarado.

> Metodologia P33V3S, etapa 4 de 12. Entradas: ideia e objetivo (etapa 1),
> pesquisa (etapa 2) e requisitos/decisões do criador de 2026-12-24 (etapa 3,
> resumidos no [`AGENTS.md`](../../AGENTS.md), seção 2). Saída: o conceito do
> sistema — o que ele é, para quem, com que palavras e com que cara — antes de
> qualquer desenho técnico (etapa 5) ou tecnologia (etapa 6).
>
> **Versão atual aprovada pelo criador em 2027-01-01 (D48), só o
> conceitual; criação ainda não.** Aprovação original em 2026-12-28,
> incluindo a matriz de viabilidade da seção 14. Etapas 5–7 continuam
> esperando um “pode” separado. **Refação conceitual de 2026-12-29 (D32):**
> documento reestruturado como centro do projeto, sem seções duplicadas,
> com casos de uso, experiência, defesa em camadas e rastreabilidade
> coerentes; nenhuma decisão anterior foi apagada. Aprovação não tranca o documento: ajustes
> futuros entram registrados, com o que mudou e por quê, varrendo onde
> mais afetarem (requisitos, circuitos lógicos e README).

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](../circuitos/02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](../circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](../circuitos/06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](../circuitos/08-compatibilidade.md) |

## Sumário

1. [Sumário executivo: a promessa](#1-sumário-executivo-a-promessa)
2. [Princípios que mandam no desenho](#2-princípios-que-mandam-no-desenho)
3. [Domínio e não-objetivos](#3-domínio-e-não-objetivos)
4. [Atores e personas](#4-atores-e-personas)
5. [Glossário](#5-glossário-as-palavras-do-projeto-sem-ambiguidade)
6. [Contexto e contêineres (C4)](#6-contexto-e-contêineres-c4)
7. [Modelo de domínio](#7-modelo-de-domínio-conceitos-e-relações)
8. [Casos de uso](#8-casos-de-uso)
9. [Experiência e imagem conceitual](#9-experiência-e-imagem-conceitual)
10. [Home isolada e defesa em camadas](#10-home-isolada-e-defesa-em-camadas)
11. [Compatibilidade sem loja](#11-compatibilidade-sem-loja)
12. [Contas e segurança](#12-contas-e-segurança)
13. [Atributos de qualidade](#13-atributos-de-qualidade)
14. [Matriz de viabilidade honesta](#14-matriz-de-viabilidade-honesta)
15. [Rastreabilidade, entrega e aprovação](#15-rastreabilidade-entrega-e-aprovação)

## 1. Sumário executivo: a promessa

O **P33VOS** (codinome forte, D41; nome oficial elegante
em aberto para escolha futura do criador com checagem de marca) é um
sistema de desktop para o dia a dia,
**simples para quem só quer usar para quem usa** e **privado por desenho**: a home
da pessoa é um cofre, cada programa roda isolado fora dela e arquivo só
atravessa a fronteira quando a pessoa aprova. Quem só quer usar tem que
se sentir confortável: quer programa .exe/.msi, baixa da fonte oficial e
instala por dois cliques no `.exe`/`.msi`; quer programa do Linux Debian,
baixa da fonte oficial e instala por dois cliques no `.deb` — **sem loja**,
sem terminal e sem palavra técnica (D31).

Por baixo, é um **fork suave simples de implementar** (D27/D28): cópia nossa
sempre colada no FreeBSD oficial, poucas peças nossas e bem separadas, sem
mexer no kernel no começo. Correção e versão nova do fabricante são trazidas
para dentro, nossas peças são reaplicadas e testadas, e só se publica verde.
Assim o sistema é nosso — nome, cara, experiência e regras — sem virar fork
divergente nem assumir suporte eterno da base.

```mermaid
flowchart TB
    P["Pessoa comum<br/>liga · entra · dois cliques"] --> C["P33VOS — nossa camada M1–M8<br/>instalador · desktop KDE Wayland · Guardião<br/>Linux Debian e Wine invisíveis · sem loja"]
    C --> B["FreeBSD oficial<br/>kernel, bootloader e base do fabricante<br/>pkgbase · atualização oficial reaplica e testa"]
    C --> H[("Home oficial<br/>o cofre")]
    C --> I[("Caixa de cada programa<br/>isolada, sem admin, sem ver o cofre")]
    H -.->|"só o que a pessoa aprovar"| I
```

**Estado honesto:** projeto conceitual atual aprovado pelo criador em
2027-01-01 (D48), **só o conceitual; criação ainda não**. Nada novo está
implementado; etapas 5–7 e criação continuam esperando um “pode”
separado do criador.

## 2. Princípios que mandam no desenho

| # | Princípio | O que ele proíbe |
|---|---|---|
| P1 | **A pessoa comum nunca vê a engrenagem** | terminal, log, jargão ou pergunta técnica no caminho feliz |
| P2 | **O cofre é a home oficial** | programa enxergando arquivo pessoal por padrão ou por conveniência |
| P3 | **Fork suave colado no oficial** | afastar da base, remendo espalhado, segurar correção do fabricante |
| P4 | **Simples de implementar primeiro** | começar pelo complexo; kernel intocado no começo (D28) |
| P5 | **Sem loja para manter** | catálogo, servidor ou curadoria nossos (D31) |
| P6 | **Defesa em camadas, sem promessa absoluta** | nunca vender “impossível de invadir” ou antivírus milagroso (D30) |
| P7 | **Honestidade provada** | anunciar compatibilidade/hardware sem teste e lista honesta |
| P8 | **Excelência absoluta documentada** | documento sem diagrama, sem referência de módulo ou desatualizado (D20/D21/D29) |

## 3. Domínio e não-objetivos

O FreeBSD é sólido, mas sai da caixa feito para quem já sabe montar o
próprio desktop: instalação por texto, ambiente gráfico por escolha e
montagem, programas Linux com configuração manual. Para a pessoa comum,
isso é uma parede. O domínio do P33VOS é **a experiência de desktop de uso
diário por cima da base oficial**: tudo entre “o sistema ligou” e “a pessoa
está trabalhando sem pensar no sistema”.

Dentro do domínio: instalar por telas guiadas; ligar e entrar sem susto
(bootloader amigável, login simples); desktop KDE limpo em sessão Wayland;
poucos programas selecionados; instalar programas .exe/.msi e Debian por dois cliques, sem loja; atualizar tudo automaticamente, sem senha e volta atrás; home isolada; contas simples e
seguras para o usuário comum; defesa em camadas mesmo se o leigo instalar
um vírus.

Fora do domínio: fork divergente ou suporte eterno da base; driver para
hardware que o FreeBSD oficial não suporta; prometer que roda tudo de Linux
ou de programas .exe/.msi; distribuir sistema proprietário de terceiro nem material do fabricante dele; copiar arte ou marca de
terceiros; começar por empresa; vender produto. É aprendizado público para
popularizar o FreeBSD e para o criador usar em casa no futuro.

**A ideia central, numa imagem:** a base oficial é o prédio do fabricante;
nossa camada é o apartamento mobiliado por cima. Quem mora não precisa
saber onde passa o cano; quem constrói não derruba a estrutura.

## 4. Atores e personas

| Ator | Quem é | O que espera do sistema |
|------|--------|-------------------------|
| **Usuário comum** | Pessoa que usa computador no dia a dia e só quer usar sem complicação | Ligar, entrar, dois cliques, tudo funcionando; nunca ver terminal nem mensagem assustadora |
| **O criador** | Dono do projeto; aprova escopo, testa artefato e autoriza publicar | Ver funcionando de verdade antes de publicar; aprender construindo; usar em casa no futuro |
| **Administrador da casa** | Quem instala e cuida do computador da família (pode ser o próprio usuário, na mesma conta única) | Instalador claro, atualização automática total, sem senha e volta atrás, senha definida na instalação; aprova administrador só no momento certo |
| **Família (opcional)** | Outras pessoas da casa, cada uma com sua conta | Cofre próprio sem enxergar o dos outros; só a conta designada aprova administrador |
| **Empresa (futuro)** | Funcionários e setor de informática | Registrado para depois (contas, regras, aprovação remota, cadastro central, suporte registrado); fora do escopo inicial |
| **Programa (aplicativo)** | Cada programa instalado, inclusive programas Linux | Rodar e guardar seus arquivos **na sua pasta isolada**, sem enxergar a home real |
| **Guardião** | Componente nosso que vigia a fronteira entre programa e home real | Só deixar arquivo passar quando o usuário escolher, nos dois sentidos |
| **Projeto FreeBSD (fabricante da base)** | Mantenedor oficial do kernel, bootloader e base | Base usada como entregue; problema da base é reportável a ele |
| **Agente de IA / contribuidor** | Quem constrói seguindo o `AGENTS.md` | Especificação sem ambiguidade: decisões fechadas, proibições e critérios de aceite |

## 5. Glossário (as palavras do projeto, sem ambiguidade)

| Termo | Significado neste projeto |
|-------|---------------------------|
| **Base oficial** | O FreeBSD como o projeto FreeBSD entrega: kernel, bootloader e sistema-base do fabricante; divergência só inventariada pela exceção D24. |
| **Nossa camada** | Tudo o que é nosso e fica por cima da base: configuração, perfil KDE, instalador gráfico, programas de fábrica, atualizador, Guardião e seleção de pacotes. |
| **Boot silencioso** | Ligar mostrando só o logo animado (arte própria). **Esc** mostra as mensagens reais de boot; Esc de novo volta ao logo. |
| **Desktop limpo** | KDE Plasma com perfil nosso em **sessão Wayland** (única do Plasma 6.8; D-22): barra embaixo, menu de programas, relógio, poucos ícones e poucos programas. Programa X11 antigo roda via **Xwayland**. |
| **pkgbase** | Sistema base empacotado: base instalada/atualizada pelo mesmo gerenciador `pkg` dos programas. É o **método recomendado** do fabricante na 15.2 e o caminho principal de M2/M4 (D-22); `freebsd-update` é só transição. |
| **Wayland / Xwayland** | **Wayland** é a sessão gráfica do desktop (login SDDM sob KWin Wayland); **Xwayland** é a ponte que roda programa X11 antigo dentro da sessão Wayland; o Wine do M8 usa **Wayland direto por padrão** e só cai para esta ponte **automaticamente se o programa exigir**, com teste na lista honesta. |
| **Dois cliques** | Abrir programa/arquivo com dois cliques, como o usuário já conhece. |
| **Programas selecionados** | A lista curta e justificada de programas pré-instalados para o dia a dia (etapa 6). |
| **Compatibilidade Linux** | Caminho principal: **VM Linux invisível** com bases **Debian (`.deb`)** dormindo até ser chamada, **contêiner isolado por aplicação**; dois cliques no pacote instala tudo sozinho. Linuxulator oficial pode ser caminho leve complementar. |
| **Lista honesta** | Documento vivo do que funciona / funciona com ressalva / não funciona na camada Linux, provado em teste. |
| **Home real** | A pasta pessoal verdadeira do usuário, com os arquivos dele. Programa nenhum enxerga ela por padrão. |
| **Home isolada** | A pasta própria de cada programa, que para ele "parece" a home. É onde ele lê e grava. Nasce como cópia da estrutura da home real, sem o sensível. |
| **Cópia da estrutura** | O nascimento da home isolada (ajuste de 27/12/2026): pastas, configurações comuns, fontes, tema e idioma copiados da home real, filtrados pela lista de sensíveis. Cópia de verdade, não atalho. |
| **Lista de sensíveis** | O que nunca copia por padrão para a home isolada (documentos, fotos, senhas, chaves, histórico, arquivos pessoais): lista segura de fábrica, ajustável pelo usuário com registro. |
| **Guardião** | O componente que controla a fronteira home isolada ↔ home real e apresenta a janela de sincronização. |
| **Sincronização** | O ato explícito, escolhido pelo usuário, de levar arquivos escolhidos de um lado para o outro da fronteira. |
| **Programas (M3)** | Poucos programas selecionados que já vêm instalados, dos pacotes oficiais. **Não há loja** (D31): programa novo entra por dois cliques no arquivo da fonte oficial, isolado. |
| **Base Linux** | Debian compartilhado dentro da VM invisível, dormindo até um programa Linux ser chamado. |
| **Contêiner da aplicação** | Caixa isolada de um programa Linux dentro da base: dependências e arquivos dele moram nela; desinstalar remove a caixa. |
| **Atualizador** | O componente que atualiza tudo sozinho, sem senha nem clique — base, programas oficiais instalados e VM Debian em ciclos separados pelo **pkgbase**, ponto de volta ZFS antes — e sabe voltar atrás. |
| **ISO testável** | A imagem bootável de cada release, asset da release sem compactar, com SHA256 e guia de teste. |
| **Painel de teste** | Ambiente que roda a ISO de verdade (tela e controles) para o criador testar antes de publicar. |
| **Conta única comum** | A conta criada na instalação: uma só para tudo, **comum no dia a dia** e autorizada a aprovar administrador com a própria senha (D-18). |
| **Elevação** | Liberar poder de administrador **só para uma ação**, com senha em janela do sistema e frase simples; terminou a ação, o poder acaba. |
| **Root trancado** | O chefe do sistema (`root`) sem login direto no uso normal; ninguém entra como chefe. |
| **P33VOS** | **Codinome forte** do sistema, da família P33V3S (D41); **nome oficial elegante em aberto**, para escolha futura do criador com checagem formal de marca antes de fechar. O desenho não depende do nome. Codinome anterior P4UOS é só registro histórico. |

## 6. Contexto e contêineres (C4)

### 6.1 Contexto — o sistema e o mundo ao redor

```mermaid
flowchart TB
    U["Usuário comum<br/>liga, entra, dois cliques"] --> S["P33VOS<br/>desktop simples e privado"]
    CR["O criador<br/>aprova, testa, autoriza publicar"] --> S
    S --> F["FreeBSD oficial<br/>kernel, bootloader, pacotes, correções"]
    S --> HW["Hardware suportado<br/>vídeo, rede, som, disco"]
    S --> DL["Fontes oficiais de programas<br/>.deb Debian · .exe/.msi"]
    T["Usuário avançado"] -.->|"Esc e terminais atrás de confirmação"| S
```

### 6.2 Contêineres — nossa camada sobre a base

```mermaid
flowchart LR
    subgraph CAMADA["Nossa camada — o que nós mantemos (M1–M8)"]
        M1["M1 Configuração"] --- M6["M6 Perfil KDE<br/>Wayland"]
        M2["M2 Instalador<br/>pkgbase"] --- M3["M3 Programas<br/>de fábrica"]
        M4["M4 Atualizador<br/>pkgbase + ponto de volta"] --- M5["M5 Guardião<br/>home isolada"]
        M7["M7 Linux invisível<br/>só Debian"] --- M8["M8 compatibilidade isolada<br/>Wayland direto"]
    end
    CAMADA --> B["Base FreeBSD oficial<br/>fork suave colado nela"]
    M5 --> H[("Home oficial — cofre")]
    M7 --> CD[("Contêiner .deb")]
    M8 --> CW[("Contêiner .exe/.msi")]
```

Leitura: a pessoa só conversa com a nossa camada; programa nenhum tem seta
direta para o cofre; a única passagem é a sincronização aprovada, vigiada
pelo **M5 — Guardião**.

## 7. Modelo de domínio (conceitos e relações)

```mermaid
classDiagram
    class Pessoa
    class ContaUnica["Conta única comum"]
    class HomeOficial["Home oficial (cofre)"]
    class Programa
    class CaixaIsolada["Caixa isolada"]
    class Sincronizacao["Sincronização aprovada"]
    class ListaHonesta["Lista honesta"]
    class BaseOficial["Base FreeBSD oficial"]
    Pessoa "1" --> "1" ContaUnica : usa todo dia
    Pessoa "1" --> "1" HomeOficial : dona
    Programa "1" --> "1" CaixaIsolada : roda dentro, sem admin
    CaixaIsolada ..> HomeOficial : nasce cópia sem o sensível
    Pessoa --> Sincronizacao : aprova item a item
    Sincronizacao --> HomeOficial : única porta
    Programa ..> ListaHonesta : estado provado em teste
    BaseOficial --> Programa : pacotes e correções oficiais
```

## 8. Casos de uso

### 8.1 Mapa — quem faz o quê

```mermaid
flowchart LR
    U["Usuário comum"]
    A["Administrador da casa"]
    subgraph S["P33VOS"]
        UC1["UC-01 Ligar e entrar"]
        UC2["UC-02 Instalar o sistema"]
        UC3["UC-03 Abrir com dois cliques"]
        UC4["UC-04 Instalar por dois cliques<br/>sem loja"]
        UC5["UC-05 Atualizar tudo automaticamente, sem senha"]
        UC6["UC-06 Rodar programa Linux<br/>Debian invisível"]
        UC7["UC-07 Sincronizar arquivos<br/>escolhidos"]
        UC8["UC-08 Ver detalhes<br/>Esc"]
        UC9["UC-09 Voltar atrás"]
        UC10["UC-10 Rodar programa .exe/.msi<br/>sem ver o Wine"]
        UC11["UC-11 Aprovar administrador<br/>só no momento certo"]
    end
    U --> UC1 & UC3 & UC4 & UC6 & UC7 & UC8 & UC10 & UC11
    A --> UC2 & UC5 & UC9 & UC11
```

### 8.2 Descrição, fluxo e critério de cada caso

**UC-01 — Ligar e entrar.** Pré-condição: sistema instalado. Fluxo: a pessoa
liga o computador → vê só o logo animado (boot silencioso) → aparece a tela
de login → digita a senha → desktop limpo aberto, pronto. Alternativa: senha
errada mostra aviso claro e deixa tentar de novo, sem travar nem assustar.
Critério: nenhum texto técnico aparece no caminho feliz.

**UC-02 — Instalar o sistema.** Pré-condição: ISO gravada em pendrive e
computador ligando por ele. Fluxo: telas gráficas guiadas — idioma/teclado →
disco (com aviso claro do que será apagado) → nome do usuário e senha →
progresso → reiniciar já no sistema instalado, caindo no UC-01. Alternativa:
cancelar antes da escrita no disco não altera nada. Critério: nenhum passo
exige terminal nem conhecimento de partição além de escolher o disco.

**UC-03 — Abrir programa/arquivo com dois cliques.** Fluxo: dois cliques no
ícone ou no arquivo → o programa abre (já dentro da sua home isolada, sem o
usuário precisar saber disso). Arquivo da home real aberto pelo gerenciador de
arquivos é entregue ao programa pelo fluxo do UC-07, não por acesso direto.

**UC-04 — Instalar programa por dois cliques (sem loja, D-29).** Fluxo:
baixar o programa da **fonte oficial** dele → dois cliques no arquivo
(`.deb` no M7, `.exe`/`.msi` no M8) → janela simples **Instalar** →
programa aparece no menu/desktop, já isolado. Não há loja, catálogo,
servidor nem curadoria nossos. Remover apaga o contêiner/caixa dele,
perguntando se guarda os arquivos aprovados.

**UC-05 — Atualizar tudo automaticamente, sem senha.** Fluxo: o sistema percebe sozinho →
sem senha nem clique → base, programas oficiais e Debian atualizam em ciclos separados → se precisar reiniciar, prepara sem forçar e confirma na próxima entrada natural, avisando em
linguagem clara e volta pelo boot silencioso. A base continua sendo a oficial
atualizada pelos canais oficiais; nossa camada se atualiza junto, sem
reescrever a base.

**UC-06 — Rodar programa Linux.** Fluxo: dois cliques num `.deb` baixado da fonte oficial (sem loja) → o sistema reconhece o pacote, acorda a base Debian na VM invisível, cria o contêiner isolado da aplicação,
instala dependências e ambiente de execução dentro dele, cria o ícone e abre como
programa comum. A pessoa leiga não precisa saber de nada. Desinstalar remove
o contêiner, perguntando guardar os arquivos. Usuário avançado pode abrir
terminais específicos (FreeBSD/Debian/contêiner) atrás de confirmação,
sem alcançar a home oficial, com ponto de volta. Se algo não puder rodar, o
sistema explica antes, em linguagem simples (lista honesta). **Fluxo super
leigo (D-17):** a janela mostra só nome e desenho do programa e um botão
grande **Instalar**; a barra fala como gente (“preparando”, “instalando”,
“quase lá”); no fim, **Pronto!** e **Abrir agora**, com ícone criado —
nenhuma palavra técnica (dependência, repositório, contêiner, VM) e erro
só em linguagem simples. **Leveza:** base mínima já instalada pronta de fábrica,
para o primeiro `.deb` não esperar baixar, compartilhada, dormindo e liberando memória,
compressão e base compartilhada (sem deduplicação padrão, D45), limpeza automática e desinstalar devolvendo o
espaço (RNF-15).

**UC-07 — Sincronizar arquivos com a home isolada (os dois sentidos).**
Fluxo sentido programa → home: o programa salvou arquivos na pasta dele; o
usuário abre a janela de sincronização, vê a lista, marca o que quer trazer
para a home real e clica em "Sincronizar". Fluxo sentido home → programa: o
usuário marca arquivos da home real para entregar ao programa (ex.: a foto que
ele vai editar) e sincroniza; o programa só enxerga aqueles. Nada atravessa
sem marcação explícita; desmarcar é o padrão para arquivo sensível. Detalhe
completo em [`docs/conceito/home-isolada.md`](../conceito/home-isolada.md).

**UC-08 — Ver detalhes do boot (Esc).** Durante o boot silencioso, apertar
**Esc** troca o logo pelas mensagens reais de boot; Esc de novo volta ao
logo. Serve para diagnóstico sem punir o usuário comum, que nunca precisa
apertar nada.

**UC-09 — Voltar atrás após atualização ruim.** Se uma atualização quebrar
algo, o administrador volta ao estado anterior pelo mecanismo de volta atrás
do atualizador (desenho na etapa 5), sem reinstalar e sem perder a home real.

**UC-10 — Rodar programa .exe/.msi sem ver o Wine.** Dois cliques num
`.exe`/`.msi` instala isolado no contêiner e cria ícone, com o Wine
escondido e configurado de fábrica; lista honesta barra antes, com
mensagem simples, o que não funciona; VM de sistema proprietário de terceiro só com licença do usuário.

**UC-11 — Aprovar administrador só no momento certo (D-18).** Pré-condição:
conta única criada na instalação, comum no dia a dia. Fluxo: ação que
precisa de administrador (atualizar o sistema, instalar para todos, mudar
configuração do sistema) → janela **do sistema** com frase simples dizendo
o que vai acontecer → pessoa digita a senha → só aquela ação roda com poder
→ terminou, o poder acaba. Alternativas: cancelar ou senha errada não faz
a ação e não quebra nada; programa isolado nunca pede nem desenha esse
pedido. Família opcional: contas/cofres separados, só a designada aprova.
Empresa fica como futuro registrado, fora do escopo inicial. Circuito:
[`docs/circuitos/09-contas-e-seguranca.md`](../circuitos/09-contas-e-seguranca.md).

```mermaid
sequenceDiagram
    actor U as Pessoa (conta comum)
    participant S as Sistema
    participant P as Programa isolado
    U->>S: ação que precisa de administrador
    S-->>U: frase simples + senha
    U->>S: senha certa
    S-->>U: ação feita, poder acabou
    P--xS: sem admin, não pede elevação
```

## 9. Experiência e imagem conceitual

![Imagem conceitual do P33VOS — as 4 telas](../../assets/conceito/conceito-p33vos-v4.png)

1. **Liga sem susto** — bootloader amigável: logo animada própria, nenhum
   log no uso normal; **Esc** mostra detalhes e menu simples (Continuar,
   Ver detalhes, Voltar à versão anterior, Desligar). A tela do firmware
   da máquina pode aparecer antes: limite declarado (D25).
2. **Entra fácil** — login familiar em sessão Wayland: avatar, nome, senha
   e entrar. Nada técnico.
3. **Usa sem pensar** — desktop KDE limpo: barra embaixo, menu de programas, relógio,
   poucos ícones, dois cliques para abrir.
4. **Seus arquivos no cofre** — home oficial no centro, programas fora
   dela; só entra e sai o que a pessoa aprovar na sincronização.

![Circuito completo do P33VOS](../../assets/conceito/circuito-completo-v6.png)

![Bootloader amigável do P33VOS](../../assets/conceito/bootloader-amigavel-v2.png)

Arte é referência do conceito aprovado: arte real, fonte suave, nada de
desenho quadrado por código. Arte nova é arquivo novo com nome novo e link
no README; arte existente nunca se substitui — as anteriores ficam como
histórico em `assets/conceito/`.

## 10. Home isolada e defesa em camadas

Cada programa vive na sua caixa, que para ele parece a home. Ela **nasce
como cópia da estrutura da home oficial** — pastas, configurações comuns,
fontes, tema e idioma — **sem o sensível**: documentos, fotos, senhas,
chaves, histórico e arquivos pessoais nunca copiam por padrão. O isolamento
vale nos dois sentidos e a única porta é a sincronização aprovada item a
item, vigiada pelo **M5 — Guardião**. Detalhe completo em
[`docs/conceito/home-isolada.md`](../conceito/home-isolada.md).

```mermaid
flowchart LR
    V["Programa de fora<br/>inclusive vírus instalado<br/>por engano"] --> C["Caixa isolada<br/>sem cofre · sem admin<br/>sem tocar na base"]
    C -.->|"não alcança"| H[("Home oficial<br/>cofre")]
    C --> D["Desinstalar remove<br/>a caixa inteira"]
    S["Ponto de volta limpo"] --> R["Voltar em um clique<br/>sem perder o cofre"]
```

**Defesa em camadas (D30):** mesmo que a pessoa leiga instale um vírus, ele
nasce preso na caixa, sem home oficial, sem administrador e sem tocar na
base lacrada; desinstalar remove contêiner e vírus junto; elevação só no
momento certo; ponto de volta limpo; atualização oficial rápida.
**Impossível absoluto não existe** e isolamento não é antivírus: a promessa
é vírus preso sem comprometer o sistema.

## 11. Compatibilidade sem loja

**Não há loja de instalação** (D31): sem catálogo, servidor nem curadoria
nossos para manter. O **M3 — Programas** é só a seleção enxuta
dos pacotes oficiais. O resto entra do jeito que o pessoa comum já
conhece: baixar da fonte oficial e clicar duas vezes.

| A pessoa quer | Ela faz | Por trás, sem ela ver | Limite honesto |
|---|---|---|---|
| Programa Linux Debian | dois cliques no `.deb` | **M7** acorda a VM Debian mínima oficial verificada, cria contêiner isolado, instala dependências dentro dele, cria ícone | só Debian; outros formatos de pacote fora do desenho inicial, sem promessa; GPU pesada/jogo pode sofrer |
| Programa .exe/.msi | dois cliques no `.exe`/`.msi` | **M8** instala isolado com Wine escondido de fábrica, cria ícone, janela em Wayland direto por padrão (Xwayland automático se exigir) | compatibilidade parcial; lista honesta barra antes; VM de sistema proprietário de terceiro só com licença da pessoa |
| Programa do sistema | já vem de fábrica | **M3** seleção oficial, atualizada com a base pelo **M4** | poucos e selecionados; favorito fora da seleção entra por dois cliques |

A base Debian tem ciclo de vida seguro (D26): origem oficial verificada,
vigilância de nova versão e correção crítica, reconstrução com ponto de
volta preservando programas — **nunca VM velha vulnerável esquecida**.
Desinstalar qualquer programa de fora remove a caixa dele, perguntando só
se guarda os arquivos aprovados.

## 12. Contas e segurança

Foco inicial no **usuário comum** (D19): uma conta só criada na instalação,
comum no dia a dia; elevação com senha só no momento certo, em janela do
sistema com frase simples, poder acabando ao terminar a ação; `root`
trancado sem login direto; programa isolado sem poder de administrador e
sem pedir senha. Família opcional com contas e cofres separados; empresa é
futuro registrado, fora do escopo inicial. Circuito:
[`docs/circuitos/09-contas-e-seguranca.md`](../circuitos/09-contas-e-seguranca.md).

## 13. Atributos de qualidade

| Atributo | Como se prova |
|---|---|
| Simplicidade | pessoa comum instala, entra e usa sem terminal; super leigo instala `.deb`/`.exe` só com Instalar → Pronto!/Abrir agora, zero jargão |
| Conforto de quem só quer usar | roteiro: instalar um `.exe` e um `.deb` da fonte oficial só com dois cliques, sem loja (RF-75) |
| Privacidade | programa de teste não lê a home oficial; sincronização só do aprovado |
| Defesa em camadas | vírus de teste preso na caixa, sem cofre/admin/base; desinstalar apaga tudo (RF-74) |
| Suporte do fabricante | inventário base/camada/módulos/remendos; correção oficial reaplica e testa, publica só verde |
| Leveza | base Debian mínima já na instalação, pronta de fábrica, compartilhada, dormindo; desinstalar devolve o espaço — medido |
| Honestidade | lista honesta só com o provado; limitações no README e neste conceitual |
| Reversibilidade | atualização que falha volta atrás sem perder o cofre |
| Aprendizagem | cada peça explicável pelo criador; código e documentação didáticos |

## 14. Matriz de viabilidade honesta

> Definida a pedido do criador em 2026-12-28, antes de implementar mais, e
> mantida na refação de 2026-12-29 (D32): o conceitual só promete o que dá
> para entregar no **fork suave simples** — camada primeiro, módulo separado
> nas portas oficiais depois, contribuição ao fabricante quando genérico e
> remendo mínimo isolado só quando inevitável (D24/D28).
>
> - **✅ Só nossa camada** — configuração, pacotes oficiais e programa
>   nosso por cima; não exige tocar na base.
> - **⚠️ Possível com limite** — a experiência dá, mas existe teto real que
>   tem de ser dito, nunca escondido.
> - **⛔ Não possível sem o fabricante** — fora do nosso alcance; avisar,
>   contornar pela camada/módulo ou contribuir ao FreeBSD.

### 14.1 A fronteira no tempo: quem manda em cada segundo

```mermaid
flowchart LR
    A["Firmware da máquina<br/>logo do fabricante<br/>⛔ fora do nosso controle"] --> B["Bootloader oficial<br/>cara nossa por cima<br/>⚠️ janela curta"]
    B --> C["Kernel e base oficiais<br/>logs silenciados por configuração<br/>✅ nossa camada assume a tela"]
    C --> D["Login, desktop, programas<br/>✅ tudo nossa camada"]
```

A promessa “simples para quem só quer usar” vale **do momento em que o sistema
assume em diante**. Antes disso manda o firmware da máquina — nenhum sistema esconde essa parte.

### 14.2 Matriz por recurso

| Recurso | Classe | Como / por quê (evidência) | Limite honesto | Alternativa / decisão recomendada |
|---|---|---|---|---|
| **Instalador simples e guiado** (próximo, próximo, concluir) | ✅ Só nossa camada | O instalador oficial `bsdinstall` é em modo texto e roteirizável por alvos separados (etapa 2, §2.7); o nosso é um programa gráfico da camada sobre as ferramentas oficiais de particionamento/instalação. Não alteramos o instalador do fabricante: simplesmente não o usamos como interface. | Precisa de vídeo/teclado/mouse funcionando no ambiente de instalação; em hardware sem driver gráfico, a tela pode cair para modo básico. | Instalador nosso em tela cheia; se o gráfico falhar, caminho de reserva simples e aviso claro — nunca terminal para o usuário comum (RI-03). |
| **Boot silencioso** (nenhum log visível) | ✅ Só nossa camada | `boot_mute` suprime a saída do console do kernel e é variável oficial do carregador (etapa 2, §2.3); `rc_startmsgs`/`rc_info` calam os serviços; menu e espera são configuração do `loader`. | Silenciar não é o mesmo que animar: a abertura bonita começa quando a nossa camada assume a tela. | Configuração oficial + tela própria assim que possível; critério RF-07 gravado em VM. |
| **Logo animado na abertura** | ⚠️ Possível com limite | A animação é arte e programa nossos, exibidos pela camada depois que a base sobe o suficiente para desenhar. O carregador oficial não tem animação simples e familiar de fábrica (etapa 2, §2.3). | Os primeiros instantes (firmware + janela do carregador) não têm a nossa animação. Prometer "logo desde o botão de ligar" seria falso. | Logo animado da nossa camada o mais cedo que a base permitir; medir e registrar esse tempo em hardware de referência. |
| **Esc mostra detalhes / Esc volta** | ⚠️ Possível com limite | Durante a nossa tela de abertura, a tecla é nossa: alternamos logo ↔ mensagens reais registradas. Antes disso, quem lê o teclado é o firmware/carregador oficial. | Esc nos primeiríssimos instantes pode abrir menu do firmware ou do carregador, fora do nosso controle. | Esc vale na abertura da camada (UC-08/RF-08); documentar que Esc muito cedo é da máquina, não do P33VOS. |
| **Login gráfico simples** | ✅ Só nossa camada | O Handbook instrui pacotes oficiais; o gerenciador de login preferido do KDE é o SDDM, instalado por `pkg` e ligado no `rc.conf` (etapa 2, §2.2), já com correções para iniciar **sob KWin Wayland**. Tema e textos são nossos. | Depende do driver gráfico suportado; sem ele, modo básico. Login em sessão X11 não existe mais no Plasma 6.8. | SDDM sob KWin Wayland com tema próprio roxo/preto, arte nossa, sem copiar tela de terceiros (RI-10, RF-68). |
| **Desktop KDE limpo** | ✅ Só nossa camada | KDE Plasma é ambiente suportado por pacote oficial, inclusive instalação mínima (etapa 2, §2.2); o **Plasma 6.8.4 é exclusivo Wayland** (6.7 foi o último com sessão X11). Perfil, barra, ícones e programas são seleção e configuração nossas. | KDE é pesado para máquina muito fraca; efeitos dependem da GPU suportada. **Sessão X11 não é entregável** pelo pacote oficial — programa X11 roda via Xwayland. | Instalação mínima + perfil nosso em **sessão Wayland desde o nascimento**; efeitos desligados por padrão em hardware fraco; Wayland direto/Xwayland automático testados na lista honesta (tela/GPU/captura). |
| **Dois cliques abre tudo** | ✅ Só nossa camada | Associações de arquivo, ícones e menu são configuração do perfil KDE (M6). | Arquivo de tipo desconhecido continua desconhecido; programa que não funciona isolado segue a regra do Guardião. | Um programa certo por tipo comum (RF-12); tipo desconhecido explica em linguagem simples. |
| **Sem loja de instalação (D-29)** | ✅ Só nossa camada | Decisão do criador: sem tempo de manter loja/catálogo/servidor/curadoria. Programas dos pacotes oficiais (`pkg`/pkgbase); resto por dois cliques da fonte oficial, isolado (M7/M8). | Descobrir programa é fora do sistema (site oficial de quem faz); não prometemos catálogo nosso. | M3 só seleção de fábrica versionada; instalação por dois cliques; lista honesta decide o que é anunciado (RF-18/RF-39/RF-75). |
| **Atualização simples com volta atrás** | ✅ Só nossa camada | O **pkgbase** (base empacotada) é o **método de instalação recomendado** do fabricante na 15.2 (etapa 2, §2.1): base e programas atualizam pelo mesmo `pkg`. Ambientes de boot ZFS (`bectl`) são clones inicializáveis que preservam o sistema anterior e são selecionáveis no carregador. Nossa parte é a janela simples e a ordem segura: **ponto de volta ZFS → base+pacotes juntos pelo pkgbase → confirmar**. `freebsd-update` fica só como transição registrada. | Volta atrás exige ZFS com ambientes de boot configurados; disco cheio limita quantos pontos cabem. | Instalador (M2) instala por pkgbase e cria ZFS com ambientes de boot por padrão; atualizador (M4) nunca atualiza base sem pacotes (módulo gráfico casa com o kernel, etapa 2, §2.8) nem sem ponto de volta (RF-67). |
| **Home isolada: cópia da estrutura sem o sensível** | ✅ Só nossa camada | Peças oficiais existem: datasets/snapshots ZFS por programa e jails/contêineres para isolar processo e rede (etapa 2, §2.5). A cópia filtrada pela lista de sensíveis, a sincronização escolhida e o Guardião são desenho nosso (RF-47). | Programa que espera a home inteira, fala com outro programa ou precisa de rede/som/câmera pode estranhar; cópia de arquivos grandes custa tempo/espaço. Níveis de confiança e privilégios por programa seguem D46 (primeira vez pergunta, sensível só com permissão, revogável), nada em silêncio. | Temporária por padrão, permanente opcional, sincronizar tudo/parte antes de destruir; teste de vazamento a cada entrega (RF-29…RF-35). |
| **Linux invisível (.deb, dois cliques)** | ⚠️ Possível com limite | Linux de verdade dentro de VM invisível sobre a base oficial do fork suave: base Debian compartilhada dormindo, contêiner isolado por aplicação, dependências instaladas dentro do contêiner; sem loja. Linuxulator pode ser caminho leve complementar. | Custo honesto mitigado pela estratégia de leveza (D-17/RNF-15): base **mínima**, **já vem junto na instalação, pronta de fábrica**, **compartilhada** entre contêineres, **dormindo e liberando memória**, **compressão e base compartilhada (sem deduplicação padrão, D45)** e **limpeza automática**; resta primeira abertura/baixa da base poder demorar, GPU pesada/jogo e hardware especial sofrerem e pacote quebrado ser possível. Nunca prometer "todo pacote do mundo". | Janela super leiga nome/desenho/**Instalar** → barra com frases de gente → **Pronto!**/**Abrir agora** e ícone, zero jargão (RF-58); desinstalar remove o contêiner **devolvendo o espaço**, perguntando guardar arquivos; terminais avançados atrás de confirmação; **lista honesta testada**; limite explicado antes (RF-48…RF-52, RF-58, RNF-15/RNF-16, RI-05, RI-24). |
| **Programas selecionados, um de cada** | ✅ Só nossa camada | Seleção mínima de pacotes oficiais com justificativa registrada (RF-14…RF-20). | Programa favorito de alguém pode não ter pacote oficial ou não rodar isolado/Linux; entra por dois cliques da fonte oficial/lista honesta, não por promessa. | Um de cada para o dia a dia; o resto por dois cliques, sem loja. |
| **Hardware se resolve sozinho** | ⚠️ Possível com limite | Dentro do hardware suportado, detectar e configurar é camada nossa: pacotes oficiais de driver gráfico (`drm-kmod` casado com o kernel), Wi-Fi por chip, som, USB (etapa 2, §2.8). A lista oficial de hardware compatível da versão é a referência. | Chip sem driver do fabricante/comunidade não ganha driver por configuração. Wi-Fi/GPU/Bluetooth recentes são o risco principal. | Lista de hardware suportado/testado no README; instalador detecta e **avisa antes** (RF-04); fora da lista, resposta honesta, não surpresa. |
| **Driver para hardware não suportado** | ⛔ Não possível sem o fabricante | Driver é código de kernel; escrevê-lo ou remendar o kernel quebra D1/D2 e nos torna mantenedores. | — | Contribuir ao projeto FreeBSD ou esperar o suporte oficial (degraus RN-04); enquanto isso, avisar e, quando houver, modo de reserva (ex.: rede cabeada, vídeo básico). |
| **Secure Boot ligado, como sai da fábrica** | ⛔ Não possível só com a camada (hoje) | A Fundação FreeBSD documenta que, no processo regular (`boot1.efi` → `loader.efi` → kernel), não há verificação criptográfica entre as etapas; o método descrito combina carregador+kernel num objeto único assinado com chaves próprias, o que altera a forma da base e exige cadastrar chaves na máquina. Isso não é "só configuração" nem vem pronto para o usuário comum. | Máquina com Secure Boot ligado pode recusar a ISO/instalação não assinada por autoridade reconhecida. | Decisão recomendada: declarar o limite no guia de teste/instalação (desligar o Secure Boot ou cadastrar chave, com passo a passo), acompanhar o suporte oficial e só prometer quando o fabricante entregar caminho pronto. Nunca esconder (RI-17). |
| **Assinatura reconhecida de fábrica** (ISO que qualquer PC aceita sem mexer na BIOS) | ⛔ Não possível sem processo externo | Assinatura reconhecida depende de autoridade de certificação/programa de assinatura e de chaves cadastradas nos firmwares — não é algo que a camada produza sozinha. | Custo, processo e manutenção de chaves fora do escopo de aprendizado atual. | SHA256 publicado para conferir a ISO (integridade), sem fingir que isso é assinatura de Secure Boot. Reavaliar só se o projeto mudar de natureza, com aprovação do criador. |
| **Esconder a tela inicial do firmware** (logo do fabricante, mensagens da máquina) | ⛔ Não possível sem o fabricante da máquina | Quem desenha antes do sistema é o firmware do computador; nenhum sistema operacional controla isso, nem sistema de terceiro. | Algumas máquinas permitem trocar/ocultar o logo nas opções do firmware, uma a uma, manualmente. | Não prometer; documentar como parte da máquina, fora do P33VOS (RI-19). |
| **Desempenho igual ou melhor que sistema de terceiro em tudo** | ⚠️ Possível com limite | Base enxuta, poucos programas e perfil limpo ajudam; KDE e home isolada têm custo, e driver gráfico/Wi-Fi mandam no resultado real. | Emulação de teste sem aceleração e hardware fraco distorcem qualquer número; programa Linux/isolado pode ser mais lento. | Medir em hardware de referência suportado e publicar os tempos (RNF-12); prometer só o medido. |
| **Suspender, bateria, impressora, Bluetooth, câmera** | ⚠️ Possível com limite | São serviços e drivers oficiais configuráveis pela camada quando o hardware é suportado. | Cada modelo é um caso: suspensão e Bluetooth em notebook recente são historicamente os pontos fracos fora do sistema proprietário de terceiro. | Entrar na lista honesta de hardware, testados modelo a modelo; botão visível só para o que foi provado (RF-13/RF-23). |
| **Atualizar sem nunca reiniciar / sem nunca quebrar** | ⛔ Não possível prometer | Troca de kernel/base exige reiniciar para valer; qualquer atualização pode falhar. O que existe oficialmente é o ponto de volta (ambientes de boot). | — | Prometer o que dá: aviso simples, ponto de volta antes, volta atrás em poucos cliques (RF-36/RF-37). Nunca "nunca quebra". |
| **Contas do usuário comum (uma conta, elevação curta, root trancado)** | ✅ Só nossa camada | Conta comum, grupos/permissões e elevação com senha são mecanismos oficiais da base configurados pela camada (M1/M2/M6); janela de frase simples é nossa. Programa isolado sem admin sai do isolamento (Guardião/contêiner). | Senha fraca e aprovação sem ler continuam risco; recuperação de senha esquecida é guiada e limitada, sem atalho milagroso. | Foco inicial no usuário comum (D-18): uma conta, elevação só da ação, `root` sem login direto, família opcional com cofres separados (RF-59…RF-63, circuito 09). |
| **Empresa (regras, aprovação remota, cadastro central)** | ⚠️ Possível com limite — **futuro, fora do escopo inicial** | Peças oficiais de contas/permissões existem, mas regra central, aprovação remota e cadastro único são produto próprio a desenhar e provar. | Pesaria no desenho simples do usuário comum se entrasse agora. | Registrado no circuito 09; só entra como decisão/entrega próprias aprovadas pelo criador, sem complicar a conta única. |
| **Mudança complexa própria em fork suave** | ⚠️ Possível com limite | Camada **M1 — Configuração** a **M8 — Compatibilidade isolada** e módulos separados nas portas oficiais permitem identidade/complexidade próprias mantendo kernel/base do fabricante; correção oficial troca a base e reaplica as peças. | Módulo precisa ser recompilado/testado a cada base; remendo excepcional cria manutenção enquanto existir. | Ordem obrigatória camada → módulo separado → contribuir ao fabricante → remendo mínimo isolado inevitável com dono/teste/revisão/plano de saída; teste automático a cada base e publicação só verde (RF-69/RF-70, modelo em `docs/arquitetura/modelo-sistema-proprio.md`). |
| **Programa Compatibilidade isolada (.exe/.msi, dois cliques)** | ⚠️ Possível com limite | Wine escondido na camada, configurado de fábrica: instala isolado no contêiner da aplicação, cria ícone, nenhuma tela/erro do Wine para leigo; a janela roda em **Wayland direto por padrão** na sessão Wayland do M6 — Perfil KDE, com **Xwayland automático só se o programa exigir**. VM de sistema proprietário de terceiro daria compatibilidade quase total, mas **só com licença do próprio usuário**. | Compatibilidade do Wine é parcial (jogo pesado, driver/serviço interno, anticópia tendem a falhar); **nunca distribuir sistema proprietário de terceiro nem material do fabricante dele**; compartilhamento de tela, GPU e captura são pontos sensíveis nos dois caminhos (direto e ponte). | Dois cliques instala e abre; lista honesta barra antes com mensagem simples e inclui o **teste de Wayland direto/Xwayland automático** (tela/GPU/captura); terminal avançado atrás de confirmação (RF-53…RF-57, RF-68, RF-76, RI-22/RI-23/RI-27/RI-34). |

> **Plano em partes (2026-12-28):** instalador nosso sobre ferramentas
> oficiais → bootloader amigável sobre o oficial → kernel configurado/módulos separados,
> base completa e oficial, sem suporte nosso à base — detalhe na
> [etapa 7, seção 2.1](etapa-07-planejamento.md).

| **Defesa em camadas contra vírus (D30)** | ⚠️ Possível com limite | Caixa isolada sem cofre/admin, base lacrada, desinstalar removendo a caixa, elevação curta, ponto de volta e atualização oficial rápida prendem o vírus mesmo instalado por engano. | **Impossível absoluto não existe**; isolamento não é antivírus e arquivo aprovado na sincronização é decisão da pessoa. | Promessa exata: vírus preso sem comprometer o sistema (RF-74); nunca “impossível de invadir”. |

### 14.3 Decisões recomendadas que saem da matriz

1. **A promessa pública é a da fronteira:** "da tela do instalador e do
   login em diante, simples para quem só quer usar" — firmware e primeiros
   instantes são da máquina e ficam declarados, não escondidos.
2. **Secure Boot é limite declarado**, com passo a passo no guia, até o
   fabricante entregar caminho pronto. SHA256 confere integridade da ISO;
   não é assinatura de Secure Boot e não será vendido como se fosse.
3. **Hardware e Linux vivem de lista honesta testada.** Recurso fora da
   lista é "não testado" ou "não funciona", nunca promessa genérica.
4. **Nada da coluna ⛔ entra por remendo espalhado.** Se for essencial, o
   caminho é camada/módulo/contribuir ao fabricante (RN-04); remendo só
   mínimo isolado, inevitável e inventariado (D-23), nunca silencioso.
5. **Contas começam pelo usuário comum (D-18):** uma conta só, comum no
   dia a dia, elevação curta com frase simples e `root` trancado; família é
   opção e empresa é futuro registrado, nunca peso no escopo inicial.
6. **Cada linha ✅/⚠️ vira teste** na entrega correspondente (matriz
   requisito → teste, RNF-14): a matriz de viabilidade não é opinião, é o
   contrato do que cada entrega tem de provar.
7. **Fork suave (sistema derivado) (D-23, 2026-12-29):** mudanças complexas na
   camada/módulos separados, contribuição ao fabricante quando genérico e
   remendo mínimo isolado só quando inevitável; correção oficial troca a
   base, reaplica as peças, passa em teste automático e só publica verde.
8. **Premissas oficiais conferidas (D-22, 2026-12-29):** pkgbase é o
   caminho principal de instalar/atualizar a base (`freebsd-update` só
   transição) e a sessão é Wayland desde o nascimento (SDDM sob KWin
   Wayland; X11 antigo via Xwayland e Wine em Wayland direto/Xwayland automático testados). Base 15.2 com suporte até
   30/09/2027, série 15 até 31/12/2029 — reconferir a cada troca de base
   (RNF-19).

### 14.4 Fontes desta matriz

Fontes oficiais já registradas na etapa 2 (Handbook, manuais `linux(4)`,
`loader(8)`, `bsdinstall(8)`, licença) e, para os pontos novos:

- Ambientes de boot ZFS e volta atrás: manual `bectl(8)` —
  <https://man.freebsd.org/cgi/man.cgi?bectl> — clones inicializáveis que
  preservam o sistema anterior, selecionáveis no carregador.
- Criação de ambiente de boot ao atualizar pelo caminho de transição:
  manual `freebsd-update.conf(5)` (opção `CreateBootEnv`) —
  <https://man.freebsd.org/cgi/man.cgi?query=freebsd-update.conf&sektion=5&apropos=0&manpath=FreeBSD+15.0-RELEASE+and+Ports>
- **Premissas de 2026-12-29 (D-22):** anúncio oficial do FreeBSD 15.2-RELEASE
  (pkgbase recomendado; suporte 15.2 até 30/09/2027, série 15 até
  31/12/2029) —
  <https://lists.freebsd.org/archives/freebsd-announce/2026-December/000375.html>;
  KDE on FreeBSD 2026Q3 (Plasma 6.7 último X11, 6.8 só Wayland, SDDM sob
  KWin Wayland) — <https://www.freebsd.org/status/report-2026-07-2026-09/kde/>;
  ports com Plasma 6.8.4 em 01/12/2026 —
  <https://cgit.freebsd.org/ports/commit/?id=a9ddf21755d34dcf9b4f63567baf4e010a68ee48>
- Secure Boot: documento da Fundação FreeBSD sobre o processo regular sem
  verificação entre etapas e o método de objeto único assinado —
  <https://freebsdfoundation.org/freebsd-uefi-secure-boot/>
- Hardware suportado por versão: notas da versão e lista de hardware
  compatível oficiais (ex. 15.2-RELEASE) —
  <https://cgit.freebsd.org/doc/tree/website/content/en/releases/15.2R/relnotes.adoc?id=cca7f4fd7949177fedd2cfb41559d3353284b877>

Antes de implementar cada linha, reconferir a fonte na versão fixada da
base (`versoes.md`), como manda a etapa 2.

## 15. Rastreabilidade, entrega e aprovação

| Decisão do criador | Onde vive neste conceitual | Prova prevista |
|---|---|---|
| Fork suave simples, suporte oficial (D24/D27/D28) | §1, §2, §14 | troca de base reaplica, testa e publica só verde |
| Bootloader amigável (D25) | §9, §14 | boot gravado em VM; Esc alcança recuperação |
| Só Debian, ciclo seguro (D26/D28) | §11, §14 | origem verificada; reconstrução crítica com volta |
| Defesa em camadas (D30) | §10, §13, §14 | vírus de teste preso; desinstalar apaga a caixa |
| Sem loja, pessoa comum confortável (D31) | §1, §11 | roteiro `.exe` + `.deb` só com dois cliques |
| Diagramas e referência M1–M8 (D20/D21) | documento inteiro | conferidor reprova ausência |
| Excelência absoluta (D29/D32) | documento inteiro | auditoria arquivo a arquivo antes de publicar |

Este documento é o **centro do projeto**: etapas 5–7, circuitos 00–09,
governança, manual e README derivam dele sem reinterpretar. Mudança de
conceito entra aqui primeiro, registrada com o que mudou e por quê, e é
varrida em tudo que afetar. Aprovação original em 2026-12-28, refação
estrutural de 2026-12-29 (D32) sem apagar decisão nenhuma e **versão
atual aprovada em 2027-01-01 (D48), só o conceitual; criação ainda
não**. Etapas 5–7 e criação continuam esperando um “pode” separado.

**Porta do especialista (D38/RF-77):** a base FreeBSD oficial é apenas a
**casca lacrada** do sistema. O usuário comum **não instala nada nela** —
tudo roda isolado por cima —, então vírus instalado por engano nunca toca a
casca. Pessoa experiente pode instalar na base só por **caminho técnico
deliberado**, com **ação humana consciente** que nenhum programa ou vírus
explora sozinho; antes, **mensagem clara** com o risco e **cancelar
visível**, e **sem confirmação expressa nada entra**, com registro e ponto
de volta. Na matriz de viabilidade: possível com limite — a porta é humana
e deliberada por desenho, nunca automática nem escondida.

## ZFS resiliente como grande diferencial (D39/RF-78)

**ZFS resiliente como grande diferencial (D39/RF-78):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.

Na matriz de viabilidade: **possível com limite declarado** — as peças são oficiais do fabricante; nossa parte é instalar/configurar por padrão, criar pontos de volta na ordem segura, agendar verificação em hora ociosa, traduzir qualquer aviso para linguagem simples e publicar medições. Falha física, disco sem redundância e trabalho não salvo continuam limites honestos.
```mermaid
flowchart LR
    G["Gravar"] --> N["Novo estado<br/>sem sobrescrever o bom"]
    N --> C{"Completou<br/>e conferiu?"}
    C -->|"sim"| A["Estado íntegro atual"]
    C -->|"energia caiu"| U["Último estado<br/>íntegro confirmado"]
    A --> P["Ponto de volta<br/>antes de risco"]
    P --> V["Voltar sem<br/>perder o cofre"]
```

## Ambiente gráfico único e original (D40/RF-79)

**Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).
Na matriz de viabilidade: **possível com limite declarado** — o KDE oficial entrega a fundação e os pontos de tema; nossa parte é desenhar a identidade inteira do zero, aprovar tela por tela com o criador e provar com captura real. Limite: tela do firmware continua fora do nosso alcance (RI-19) e nenhum visual é anunciado antes do veredito do criador.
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

## Atualização automática total e Debian já na instalação (D42/RF-80)

**Atualização automática total e Debian já na instalação (D42/RF-80):** tudo atualiza **sozinho, sem senha, sem forçar e sem a pessoa precisar ver ou clicar** — **base FreeBSD oficial**, **programas oficiais instalados** e **VM Debian** — em **ciclos separados**, só de origem oficial verificada, com **ponto de volta** antes, teste e **falha voltando sozinha** com aviso simples depois. Quem executa é serviço do sistema com poder estreito e registrado, nunca programa de fora nem elevação aberta; reinício nunca é forçado no meio do trabalho — quando a troca exigir boot, ela é preparada e confirmada na próxima entrada natural. A **VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica**, para o primeiro `.deb` não esperar baixar; o incremento inicial é enxuto (cerca de 220–330 MiB de referência, D45) e medido por entrega. Se a Debian instalada estiver atrás de correção crítica, ela atualiza automaticamente em segundo plano e uso novo inseguro é barrado com frase simples até ficar segura.

```mermaid
flowchart TB
    S["Serviço do sistema<br/>sem senha nem clique"] --> B["Base FreeBSD oficial<br/>pkgbase + ponto de volta"]
    S --> P["Programas oficiais instalados<br/>mesmo pkg"]
    S --> D["VM Debian já instalada<br/>ciclo próprio"]
    B --> T{"Teste verde?"}
    P --> T
    D --> T
    T -->|"sim"| OK["Confirma sozinho"]
    T -->|"não"| V["Volta atrás sozinho<br/>aviso simples depois"]
```

## Ícone discreto de atualização (D43/RF-81)

**Ícone discreto de atualização (D43/RF-81):** durante a atualização automática (D42), aparece **um único ícone ao lado do relógio** na barra, para a pessoa saber que eventual lentidão de rede ou desempenho vem da atualização — sem precisar abrir nada nem fazer nada. Ao começar, um **aviso rápido de poucos segundos** surge na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco**, sem botão obrigatório e sem interromper o trabalho; ele some sozinho. O ícone fica só enquanto atualiza e **desaparece ao terminar**; clicar nele é opcional e mostra só frase simples do estado, nunca palavra técnica, senha ou pedido de ação. Falha continua avisada depois, em frase simples, sem travar o uso (D42). Nada de janela no meio da tela, som ou insistência: ciência discreta, trabalho intacto.

```mermaid
flowchart LR
    A["Atualização automática<br/>começou (D42)"] --> I["Ícone ao lado<br/>do relógio"]
    A --> P["Aviso de poucos segundos<br/>parte inferior, escondido"]
    P --> S["Some sozinho<br/>sem roubar foco"]
    I --> T{"Terminou?"}
    T -->|"não"| I
    T -->|"sim"| F["Ícone desaparece<br/>trabalho intacto"]
```

## Ícone discreto também na atualização da VM Debian (D44/RF-82)

**Ícone discreto também na atualização da VM Debian (D44/RF-82):** o sistema sabe, por trás, quando a **VM Debian** precisa atualizar — nova versão, correção comum ou crítica e fim de suporte — e **acompanha o andamento** da atualização automática dela (D42) sem a pessoa precisar ver, clicar ou pôr senha. Para a pessoa, é **o mesmo sinal único** de qualquer atualização: **um único ícone ao lado do relógio** enquanto atualiza e **aviso rápido de poucos segundos** na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco** nem interromper o trabalho; o ícone **desaparece ao terminar**. Nunca ícone separado, palavra técnica, nome de máquina virtual, senha ou pedido de ação: a pessoa só sabe que eventual lentidão de rede ou desempenho vem de uma atualização. Falha ou reconstrução volta atrás sozinha e avisa depois em frase simples, sem travar o uso.

```mermaid
flowchart LR
    M7["M7 — Linux invisível<br/>sabe que a VM Debian<br/>precisa atualizar"] --> M4["M4 — Atualizador<br/>acompanha o andamento<br/>por trás"]
    M4 --> M6["M6 — Perfil KDE<br/>mesmo sinal único"]
    M6 --> I["Um único ícone<br/>ao lado do relógio"]
    M6 --> A["Aviso de poucos segundos<br/>parte inferior, escondido"]
    I --> T{"Terminou?"}
    T -->|"não"| I
    T -->|"sim"| F["Ícone desaparece<br/>trabalho intacto"]
```

## Debian enxuto na instalação, funcional e completo (D45/RF-83)

**Debian enxuto na instalação, funcional e completo (D45/RF-83):** a VM Debian já vem junto na instalação (D42), mas **não é a ISO instaladora gigante do Debian** — é uma **base Debian mínima oficial, sem desktop**, já instalada e compactada. “Completo” significa base oficial com kernel, rede, segurança, `apt/dpkg` e acesso a todo o repositório Debian; **não** significa tudo pré-instalado. Referência medida na listagem das imagens cloud oficiais do Debian 13 amd64 datada de 2026-12-17: `genericcloud` em **217,88 MiB** (`tar.xz`) e `generic` em **307,40 MiB** (`tar.xz`) — ou seja, incremento inicial realista de **cerca de 220–330 MiB** na mídia, antes de otimização própria, sempre medido e publicado por entrega, nunca prometido de cabeça. A variante `generic` é o ponto de partida seguro por compatibilidade; `genericcloud`, menor, só entra se bootar e passar nos testes no bhyve. A base nasce **compartilhada e somente leitura** para todos os contêineres `.deb`, transportada compactada (por exemplo `tar.xz`, SquashFS ou EROFS, a provar na etapa física) e instalada em **disco virtual esparso sobre ZFS comprimido** (LZ4 por desempenho; zstd baixo/médio só se espaço mandar e o custo for medido): a VM enxerga espaço confortável, mas o disco só ocupa o que foi gravado. Cada programa guarda só a camada dele; **dependências entram sob demanda**, uma vez só e compartilhadas, da fonte oficial Debian, sem recomendações por padrão e com exceções testadas por programa quando uma recomendação for necessária à função. Cache de pacotes, logs e temporários são limpos automaticamente, descarte/`fstrim` periódico devolve blocos ao ZFS, pontos de volta de atualização expiram depois da prova e desinstalar devolve o espaço do contêiner. **Deduplicação ZFS não é padrão**: base compartilhada, clones e snapshots resolvem sem cobrar RAM/CPU da deduplicação. Limites honestos: programa pesado continua ocupando o espaço real das bibliotecas dele; dependência ainda não incluída precisa de internet na primeira instalação; incluir de fábrica um conjunto comum de bibliotecas gráficas/multimídia reduz esse risco ao preço de mídia um pouco maior; espaço inicial pequeno não garante espaço final — uso real é medido, limpo sozinho no que for seguro e mostrado em linguagem simples, com detalhe para suporte. Fontes conferidas em 2026-12-31: [listagem das imagens cloud do Debian 13](https://mirrors.ustc.edu.cn/debian-cdimage/cloud/trixie/latest), [wiki oficial de imagens cloud do Debian](https://wiki.debian.org/Cloud), [listagem oficial da mídia de instalação](https://cdimage.debian.org/mirror/cdimage/release/current/amd64/iso-cd/), [manual do apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) e [compressão no OpenZFS](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Data%20Storage/Compression.html). Nada implementado ainda.

```mermaid
flowchart TB
    M["Mídia de instalação<br/>base Debian mínima compactada<br/>cerca de 220–330 MiB de referência"] --> B["Base Debian compartilhada<br/>somente leitura, sem desktop"]
    B --> Z["Disco virtual esparso<br/>ZFS comprimido"]
    Z --> C1["Contêiner do programa A<br/>só a camada dele"]
    Z --> C2["Contêiner do programa B<br/>só a camada dele"]
    D["Dependência que falta"] -->|"sob demanda, uma vez só<br/>fonte oficial Debian"| B
    C1 -->|"desinstalar"| L["Espaço devolvido<br/>cache limpo"]
    C2 -->|"desinstalar"| L
```

## Cinco decisões da home isolada fechadas (D46/RF-84)

**Cinco decisões da home isolada fechadas (D46/RF-84):** aprovado pelo criador em 2027-01-01, fechando as cinco decisões que estavam em aberto na home isolada. **1) Arrependimento de 30 dias:** ao fechar um programa sem guardar nada no cofre, a caixa temporária fica **lacrada por 30 dias** para arrependimento — reaberta só pelo Guardião, só para a pessoa escolher o que sincronizar — e depois é destruída de vez, liberando o espaço. **2) Privilégios por programa, como em celular:** na primeira vez que o programa usa um privilégio, o sistema pergunta em linguagem simples se aceita; o básico (rede e som) nasce liberado por padrão, e o sensível (microfone, câmera, área de transferência, pendrive e impressão) só passa com permissão da pessoa na hora, revogáveis, podendo dar e tirar privilégios depois, por programa e por conta. A identificação é **pelo uso real**: a tentativa é barrada antes de passar e o pedido aparece na primeira tentativa, pois programa de fora nem sempre declara tudo antes — nada passa em silêncio. **3) Limite de espaço flexível:** a caixa cresce conforme o programa precisa, sem teto fixo que quebre programa legítimo; se crescer demais, o sistema avisa em linguagem simples e a pessoa pode apertar ou soltar o limite por programa, sem apagar arquivo antigo por conta própria. **4) Pontos de volta de 30 dias:** a home permanente guarda pontos de volta dos **últimos 30 dias**; os mais antigos expiram sozinhos para não encher o disco, e voltar no tempo é só dentro daquela caixa, sem tocar no cofre nem no resto. **5) Programa que não funciona isolado:** primeiro ganha **home isolada permanente, por tempo indefinido** — mesma casa sempre, configurações e arquivos lá dentro, continuando sem enxergar o cofre nem o sistema; se nem assim funcionar, o sistema avisa em linguagem simples que será necessário usar **sem isolamento**, explica o risco e só instala assim com **permissão expressa** da pessoa, com **cancelar visível**, registro e ponto de volta — nunca em silêncio, nunca como plano B automático do Guardião. Detalhe: `docs/conceito/home-isolada.md` §11.4, circuitos 03/04, RF-84/RI-42/CU-26, ADR-024, risco R-25. Nada implementado ainda.

```mermaid
flowchart TD
    A[Programa abre na caixa isolada] --> B{Precisa de privilégio sensível?}
    B -->|primeira vez| C[Sistema pergunta em linguagem simples]
    C -->|aceita| D[Privilégio vale só para este programa]
    C -->|nega| E[Continua sem o privilégio]
    B -->|básico: rede e som| D
    A --> F{Funciona isolado?}
    F -->|temporária não| G[Home permanente por tempo indefinido]
    G -->|nem assim| H[Aviso simples: uso sem isolamento]
    H -->|permissão expressa| I[Instala sem isolamento, registrado]
    H -->|cancelar| J[Não instala]
    A --> K[Fecha sem guardar: caixa lacrada 30 dias]
    G --> L[Pontos de volta dos últimos 30 dias]
```

Em uma frase: arrependimento e pontos de volta de 30 dias, privilégios perguntados na primeira vez e revogáveis, espaço flexível com aviso, e sem isolamento só com aviso e permissão expressa.

## Pontos de volta pontuais, só em mudanças reais (D47/RF-85)

**Pontos de volta pontuais, só em mudanças reais (D47/RF-85):** aprovado pelo criador em 2027-01-01. Ponto de volta **não nasce por calendário nem por ligar o computador**: ele é criado **pontualmente, só antes de mudança real** no sistema ou na home — atualização da base/programas/Debian, instalação, desinstalação ou atualização de programa, mudança importante de configuração, sincronização relevante para o cofre, instalação sem isolamento e porta do especialista. Ligar, desligar, entrar na conta, abrir/fechar programa sem mudança relevante e passar o dia **não criam ponto novo**, para economizar espaço. Se nada mudou desde o último ponto, nenhum ponto duplicado é criado. A **retenção continua de 30 dias** (D46): pontos de mudanças reais dos últimos 30 dias ficam guardados e os mais antigos expiram sozinhos, liberando o espaço; voltar no tempo é só dentro do sistema/home afetado, sem tocar no cofre. Detalhe: circuitos 03/05, fluxograma completo, RF-85/RI-43/CU-27, ADR-025, risco R-26. Nada implementado ainda.

```mermaid
flowchart TD
    A[Ligou o computador / entrou na conta] --> B{Houve mudança real?}
    B -->|não: só ligou, abriu ou fechou| C[Nenhum ponto novo<br/>espaço economizado]
    B -->|sim: atualização, instalação,<br/>configuração, sincronização relevante| D[Cria ponto de volta<br/>antes da mudança]
    D --> E[Mudança acontece e é provada]
    E --> F[Ponto guardado por 30 dias]
    F --> G[Mais de 30 dias: expira sozinho<br/>e libera o espaço]
```

Em uma frase: ponto de volta só em mudança real, nunca por ligar o computador, guardado por 30 dias.
