# Etapa 4 — Projeto conceitual

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Wine invisível](../../src/m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> **Governança e qualidade (D22/RF-66):** riscos, testes/portões, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção, versionamento/releases/rollback e rastreabilidade completa em [`docs/governanca-e-qualidade/`](../governanca-e-qualidade/README.md) — padrão de grande empresa, nada inventado, limite honesto declarado.

> Metodologia P33V3S, etapa 4 de 12. Entradas: ideia e objetivo (etapa 1),
> pesquisa (etapa 2) e requisitos/decisões do criador de 2026-12-24 (etapa 3,
> resumidos no [`AGENTS.md`](../../AGENTS.md), seção 2). Saída: o conceito do
> sistema — o que ele é, para quem, com que palavras e com que cara — antes de
> qualquer desenho técnico (etapa 5) ou tecnologia (etapa 6).
>
> **Aprovado pelo criador em 2026-12-28**, incluindo a matriz de
> viabilidade da seção 14. Aprovação não tranca o documento: ajustes
> futuros entram registrados, com o que mudou e por quê, varrendo onde
> mais afetarem (requisitos, circuitos lógicos e README).

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Camada de configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador gráfico** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](../circuitos/02-instalador.md) |
| **M3** | **Programas de fábrica** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar com um clique pelo **pkgbase**, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M5** | **Guardião da home isolada** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](../circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE (desktop e login)** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux por VM invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](../circuitos/06-linux.md) |
| **M8** | **Windows por Wine invisível** | programa Windows (.exe/.msi) com dois cliques, isolado, sem a pessoa ver o Wine; janela via **Xwayland** | [`src/m8-windows/`](../../src/m8-windows/README.md) | [08 Windows](../circuitos/08-windows.md) |


## 1. Domínio: o problema e o mundo do sistema

O FreeBSD é um sistema sólido, mas, do jeito que sai da caixa, ele é feito
para quem já sabe montar o próprio desktop: instalar é por texto, o ambiente
gráfico é escolha e montagem do usuário, e programas Linux exigem
configuração manual. Para o usuário comum — que só quer ligar, entrar, abrir
o navegador e os documentos, como faz no Windows — isso é uma parede.

O domínio deste projeto é **a experiência de desktop de uso diário por cima
de uma base oficial**: tudo o que fica entre "o FreeBSD ligou" e "a pessoa
está trabalhando sem pensar no sistema". Dentro do domínio:

- ligar e entrar sem susto (boot silencioso, login simples);
- instalar por telas gráficas guiadas;
- usar um desktop limpo e familiar (KDE Plasma, dois cliques);
- ter poucos programas, selecionados para o dia a dia;
- instalar e atualizar programas/sistema com um clique, com volta atrás;
- rodar programas Linux pela compatibilidade nativa já configurada;
- proteger os arquivos do usuário de cada programa (home isolada);
- **contas simples e seguras para o usuário comum** (uma conta só, comum
  no dia a dia, elevação com senha só no momento certo — D-18).

Fora do domínio (não-objetivos): alterar kernel/bootloader, manter base
própria, suportar hardware que o FreeBSD oficial não suporta, prometer que
"roda tudo de Linux", copiar arte/marca de terceiros, vender produto e
**começar por empresa** (contas/regras/aprovação remota/cadastro central
são futuro registrado em D-18; o foco inicial é o usuário comum).
É aprendizado público: popularizar o FreeBSD mostrando que ele pode ser
simples, e o criador usar em casa no futuro.

**A ideia central, numa imagem:** a base oficial é o prédio (estrutura,
encanamento, elétrica — do fabricante, nunca fork divergente); a nossa camada
é o apartamento mobiliado e arrumado por cima dela. Quem mora não precisa
saber onde passa o cano; quem constrói não mexe na estrutura do prédio.

## 2. Atores

| Ator | Quem é | O que espera do sistema |
|------|--------|-------------------------|
| **Usuário comum** | Pessoa que usa computador no dia a dia e conhece o jeito Windows de usar | Ligar, entrar, dois cliques, tudo funcionando; nunca ver terminal nem mensagem assustadora |
| **O criador** | Dono do projeto; aprova escopo, testa artefato e autoriza publicar | Ver funcionando de verdade antes de publicar; aprender construindo; usar em casa no futuro |
| **Administrador da casa** | Quem instala e cuida do computador da família (pode ser o próprio usuário, na mesma conta única) | Instalador gráfico claro, atualização com um clique e volta atrás, senha definida na instalação; aprova administrador só no momento certo |
| **Família (opcional)** | Outras pessoas da casa, cada uma com sua conta | Cofre próprio sem enxergar o dos outros; só a conta designada aprova administrador |
| **Empresa (futuro)** | Funcionários e setor de informática | Registrado para depois (contas, regras, aprovação remota, cadastro central, suporte registrado); fora do escopo inicial |
| **Programa (aplicativo)** | Cada programa instalado, inclusive programas Linux | Rodar e guardar seus arquivos **na sua pasta isolada**, sem enxergar a home real |
| **Guardião da home isolada** | Componente nosso que vigia a fronteira entre programa e home real | Só deixar arquivo passar quando o usuário escolher, nos dois sentidos |
| **Projeto FreeBSD (fabricante da base)** | Mantenedor oficial do kernel, bootloader e base | Base usada como entregue; problema da base é reportável a ele |
| **Agente de IA / contribuidor** | Quem constrói seguindo o `AGENTS.md` | Especificação sem ambiguidade: decisões fechadas, proibições e critérios de aceite |

## 3. Glossário (as palavras do projeto, sem ambiguidade)

| Termo | Significado neste projeto |
|-------|---------------------------|
| **Base oficial** | O FreeBSD como o projeto FreeBSD entrega: kernel, bootloader e sistema-base do fabricante; divergência só inventariada pela exceção D24. |
| **Nossa camada** | Tudo o que é nosso e fica por cima da base: configuração, perfil KDE, instalador gráfico, programas de fábrica, atualizador, Guardião e seleção de pacotes. |
| **Boot silencioso** | Ligar mostrando só o logo animado (arte própria). **Esc** mostra as mensagens reais de boot; Esc de novo volta ao logo. |
| **Desktop limpo** | KDE Plasma com perfil nosso em **sessão Wayland** (única do Plasma 6.8; D-22): barra embaixo, iniciar, relógio, poucos ícones e poucos programas. Programa X11 antigo roda via **Xwayland**. |
| **pkgbase** | Sistema base empacotado: base instalada/atualizada pelo mesmo gerenciador `pkg` dos programas. É o **método recomendado** do fabricante na 15.2 e o caminho principal de M2/M4 (D-22); `freebsd-update` é só transição. |
| **Wayland / Xwayland** | **Wayland** é a sessão gráfica do desktop (login SDDM sob KWin Wayland); **Xwayland** é a ponte que roda programa X11 antigo (inclusive o Wine do M8) dentro da sessão Wayland, com teste na lista honesta. |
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
| **Programas de fábrica (M3)** | Poucos programas selecionados que já vêm instalados, dos pacotes oficiais. **Não há loja** (D31): programa novo entra por dois cliques no arquivo da fonte oficial, isolado. |
| **Base Linux** | Debian compartilhado dentro da VM invisível, dormindo até um programa Linux ser chamado. |
| **Contêiner da aplicação** | Caixa isolada de um programa Linux dentro da base: dependências e arquivos dele moram nela; desinstalar remove a caixa. |
| **Atualizador** | O componente que atualiza sistema e programas com um clique — base e programas juntos pelo **pkgbase**, ponto de volta ZFS antes — e sabe voltar atrás. |
| **ISO testável** | A imagem bootável de cada release, asset da release sem compactar, com SHA256 e guia de teste. |
| **Painel de teste** | Ambiente que roda a ISO de verdade (tela e controles) para o criador testar antes de publicar. |
| **Conta única comum** | A conta criada na instalação: uma só para tudo, **comum no dia a dia** e autorizada a aprovar administrador com a própria senha (D-18). |
| **Elevação** | Liberar poder de administrador **só para uma ação**, com senha em janela do sistema e frase simples; terminou a ação, o poder acaba. |
| **Root trancado** | O chefe do sistema (`root`) sem login direto no uso normal; ninguém entra como chefe. |
| **P4UOS** | *Private for you OS* — “privado para você”: o nome do sistema, fechado pelo criador em 2026-12-28. **P**rivate = isolamento, **4U** = facilidade, **OS** integrado. |

## 4. Contexto (C4, nível 1): o sistema e o mundo ao redor

```mermaid
flowchart TB
    usuario["Usuário comum<br/>liga, entra, dois cliques"]
    criador["O criador<br/>aprova, testa, autoriza publicar"]
    subgraph sistema["P4UOS"]
        camada["Nossa camada<br/>configuração · perfil KDE · instalador gráfico<br/>programas de fábrica · atualizador · Guardião da home isolada"]
        base["Base oficial FreeBSD — em fork suave<br/>kernel e bootloader originais"]
        camada -->|"configura e usa,<br/>sem alterar"| base
    end
    freebsd["Projeto FreeBSD<br/>(fabricante da base)"]
    programas["Programas<br/>nativos e Linux"]
    arquivos["Home real do usuário<br/>arquivos pessoais"]
    usuario -->|"usa todo dia"| camada
    criador -->|"testa a ISO no painel<br/>antes de publicar"| sistema
    freebsd -->|"entrega e suporta<br/>a base oficial"| base
    camada -->|"instala, atualiza e<br/>isola cada um"| programas
    programas -.->|"NÃO enxerga direto;<br/>só via sincronização escolhida"| arquivos
    camada -->|"Guardião controla<br/>a fronteira"| arquivos
```

Leitura do diagrama: o usuário só conversa com a nossa camada; a camada só
**configura e usa** a base oficial, nunca a altera; programa nenhum tem seta
direta para a home real — a única passagem é a sincronização que o usuário
escolhe, vigiada pelo Guardião.

## 5. Casos de uso

### 5.1 Mapa de casos de uso

```mermaid
flowchart LR
    u["Usuário comum"]
    a["Administrador da casa"]
    p["Programa"]
    subgraph s["P4UOS"]
        uc1["UC-01 Ligar e entrar"]
        uc2["UC-02 Instalar o sistema"]
        uc3["UC-03 Abrir programa/arquivo<br/>com dois cliques"]
        uc4["UC-04 Instalar programa<br/>por dois cliques (sem loja)"]
        uc5["UC-05 Atualizar com<br/>um clique"]
        uc6["UC-06 Rodar programa Linux"]
        uc7["UC-07 Sincronizar arquivos<br/>com a home isolada"]
        uc8["UC-08 Ver detalhes do boot<br/>(Esc)"]
        uc9["UC-09 Voltar atrás<br/>após atualização ruim"]
        uc10["UC-10 Rodar programa Windows<br/>sem ver o Wine"]
        uc11["UC-11 Aprovar administrador<br/>só no momento certo"]
    end
    u --> uc1 & uc3 & uc4 & uc6 & uc7 & uc8 & uc10 & uc11
    a --> uc2 & uc5 & uc9 & uc11
    p --> uc7
```

### 5.2 Descrição dos casos de uso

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

**UC-05 — Atualizar com um clique.** Fluxo: aviso discreto de atualização →
um clique → sistema e programas atualizam → se precisar reiniciar, avisa em
linguagem clara e volta pelo boot silencioso. A base continua sendo a oficial
atualizada pelos canais oficiais; nossa camada se atualiza junto, sem
reescrever a base.

**UC-06 — Rodar programa Linux.** Fluxo: dois cliques num `.deb` baixado da fonte oficial (sem loja) → o sistema reconhece o pacote, acorda a base Debian
(Debian) na VM invisível, cria o contêiner isolado da aplicação,
instala dependências (Java etc.) dentro dele, cria o ícone e abre como
programa comum. A pessoa leiga não precisa saber de nada. Desinstalar remove
o contêiner, perguntando guardar os arquivos. Usuário avançado pode abrir
terminais específicos (FreeBSD/Debian/contêiner) atrás de confirmação,
sem alcançar a home oficial, com ponto de volta. Se algo não puder rodar, o
sistema explica antes, em linguagem simples (lista honesta). **Fluxo super
leigo (D-17):** a janela mostra só nome e desenho do programa e um botão
grande **Instalar**; a barra fala como gente (“preparando”, “instalando”,
“quase lá”); no fim, **Pronto!** e **Abrir agora**, com ícone criado —
nenhuma palavra técnica (dependência, repositório, contêiner, VM) e erro
só em linguagem simples. **Leveza:** base mínima baixada só no primeiro
uso de o `.deb`, compartilhada, dormindo e liberando memória,
compressão/deduplicação, limpeza automática e desinstalar devolvendo o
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

**UC-10 — Rodar programa Windows sem ver o Wine.** Dois cliques num
`.exe`/`.msi` instala isolado no contêiner e cria ícone, com o Wine
escondido e configurado de fábrica; lista honesta barra antes, com
mensagem simples, o que não funciona; VM Windows só com licença do usuário.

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

## 6. Home isolada — resumo (detalhe no documento próprio)

A ideia: **cada programa vive na sua própria pasta**, que para ele parece ser
a home do usuário. Essa pasta **nasce como cópia da estrutura da home real**
— mesmas pastas, configurações comuns, fontes, tema e idioma, para o
programa encontrar o ambiente que espera — **sem compartilhar o sensível**:
documentos, fotos, senhas, chaves, histórico e arquivos pessoais nunca
copiam por padrão, por uma lista segura de fábrica ajustável pelo usuário
(ajuste do criador, 27/12/2026). Ele lê, grava, cria configuração e cache
ali, na cópia — e não enxerga documento, foto nem senha guardados na home
real. O isolamento vale
**nos dois sentidos**:

1. **Programa → home real:** o programa não alcança os arquivos do usuário;
   o que ele produz fica na pasta dele até o usuário trazer, escolhendo.
2. **Home real → programa:** o usuário não "expõe a home inteira" para usar
   um programa; ele entrega só os arquivos marcados na janela de sincronização.

Quem vigia a fronteira é o **Guardião**: ele cria a pasta isolada de cada
programa, apresenta a janela de sincronização (ver a tela 4 da imagem
conceitual) e registra o que atravessou, quando e por escolha de quem. A
promessa honesta: isso reduz muito o estrago de programa curioso ou
comprometido, mas não é antivírus nem cofre — arquivo que o usuário marca e
sincroniza, ele entregou; a interface tem de deixar isso óbvio sem assustar.

O desenho completo — problema, modelo de ameaça em linguagem simples, regras
da fronteira, exceções e perguntas em aberto — está em
[`docs/conceito/home-isolada.md`](../conceito/home-isolada.md), com a arte
`conceito-home-isolada.png`. Este resumo não substitui aquele documento;
mudança de conceito na home isolada se faz lá e se reflete aqui.

## 7. Imagem conceitual e circuito completo

![Imagem conceitual — as 4 telas do sistema](../../assets/conceito/conceito-sistema.png)

As quatro telas que definem a cara do sistema (arte própria, roxo/preto,
desenho limpo, sem copiar marca de ninguém):

1. **Boot silencioso** — fundo preto, só o logo animado e a indicação discreta
   de carregamento. Nada de texto correndo. Esc mostra os detalhes (UC-08).
2. **Login** — logo, "Bem-vindo", campo de senha e botão **Entrar**. Só isso.
3. **Desktop KDE limpo** — papel de parede roxo/preto com o logo, poucos
   ícones (Arquivos, Navegador), barra embaixo com **Iniciar** e relógio.
4. **Sincronização da home isolada** — duas colunas ("Pasta do programa
   (isolada)" × "Sua home real (protegida)"), caixas de marcação por arquivo
   e botão **Sincronizar**. É a tela que torna o isolamento visível e simples.

![Circuito completo do sistema](../../assets/conceito/circuito-completo.png)

O circuito inteiro, do ligar ao atualizar: **firmware → boot silencioso →
login → desktop KDE limpo → programas isolados → programas de fábrica/atualização**, e de
volta ao início ao reiniciar — tudo apoiado sobre a **base oficial FreeBSD
em fork suave**, com o Linux por VM invisível (Debian, contêiner por aplicação) e a lista
honesta ao lado. É este circuito que as etapas 5 e 6 detalham sem quebrar
nenhuma seta dele.

Regra de arte: esta imagem é o conceito aprovado a ser perseguido na
implementação ("visual idêntico ao conceito": arte real, fonte suave, nada de
desenho quadrado por código). Arte nova é arquivo novo com nome novo e link
no README; nunca se substitui arte existente.

## 8. O que esta etapa entrega para a próxima

- Domínio e não-objetivos fechados (seção 1) e atores nomeados (seção 2).
- Glossário único (seção 3): etapa 5 e 6 usam estas palavras com estes sentidos.
- Contexto C4 nível 1 (seção 4) e casos de uso UC-01…UC-11 (seção 5), que a
  etapa 5 transforma em módulos/fluxos e a etapa 7 em critérios de aceite.
- Home isolada resumida e apontada para o documento próprio (seção 6).
- Imagem conceitual das 4 telas e diagrama do circuito completo (seção 7).

---

## 9. Imagem conceitual atual (v2) e leitura das 4 telas

![Imagem conceitual do P4UOS — as 4 telas](../../assets/conceito/conceito-p4uos-v2.png)

1. **Liga sem susto** — logo animado em arte própria, sem log na tela; Esc
   mostra as mensagens reais e Esc volta. É a promessa "simples como o
   Windows" já no primeiro segundo.
2. **Entra fácil** — login familiar: avatar, nome, campo de senha com seta,
   "esqueci minha senha" e opções de entrada. Nada técnico.
3. **Usa sem pensar** — desktop limpo estilo KDE: barra embaixo, Iniciar,
   relógio, poucos ícones, dois cliques para abrir.
4. **Seus arquivos no cofre** — a home oficial no centro, programas fora
   dela; só entra e sai o que o usuário aprovar na sincronização.

A imagem antiga continua guardada em `assets/conceito/conceito-sistema.png`
(arte nunca se substitui); a v2 é a referência visual atual e toda captura
real de entrega é comparada com ela.

## 10. Contexto C4 nível 1 e contêineres nível 2

```mermaid
flowchart TB
    U["Usuário comum<br/>instala, entra, usa"] --> S["P4UOS<br/>desktop simples e privado"]
    S --> F["FreeBSD oficial<br/>kernel, bootloader, pacotes, atualizações"]
    S --> L["Programas Linux<br/>via compatibilidade nativa"]
    S --> H["Hardware do computador<br/>vídeo, rede, som, disco"]
    T["Usuário técnico<br/>quer ver os detalhes"] -.->|Esc no boot| S
```

```mermaid
flowchart LR
    subgraph P4UOS["Nossa camada (o que nós mantemos)"]
        M1[M1 Configuração] --- M6[M6 Perfil KDE]
        M2[M2 Instalador] --- M3[M3 Programas]
        M4[M4 Atualizador] --- M5[M5 Guardião]
        M7[M7 Linux + lista honesta]
    end
    P4UOS --> B["Base oficial do fork suave"]
```

## 11. Casos de uso (diagramas)

```mermaid
flowchart LR
    U((Usuário)) --> UC1[UC-01 Ligar e entrar]
    U --> UC2[UC-02 Instalar por telas gráficas]
    U --> UC3[UC-03 Abrir programa com dois cliques]
    U --> UC4[UC-04 Instalar por dois cliques]
    U --> UC5[UC-05 Atualizar com um clique]
    U --> UC6[UC-06 Abrir programa isolado]
    U --> UC7[UC-07 Sincronizar arquivos escolhidos]
    U --> UC8[UC-08 Abrir programa Linux]
    U --> UC9[UC-09 Voltar atrás se atualizar falhar]
    UC6 -.->|inclui| UC7
    UC5 -.->|inclui| UC9
```

## 12. Modelo de domínio (conceitos e relações)

```mermaid
classDiagram
    class Usuario
    class HomeOficial["Home oficial (cofre)"]
    class HomeIsolada
    class Programa
    class Sincronizacao
    class ListaHonesta
    class ContaUnica["Conta única comum"]
    class Elevacao["Elevação só da ação"]
    Usuario "1" --> "1" HomeOficial : dona
    Programa "1" --> "1" HomeIsolada : roda dentro
    HomeIsolada ..> HomeOficial : nasce cópia sem o sensível
    Usuario --> Sincronizacao : aprova item a item
    Sincronizacao --> HomeOficial : única porta
    Programa ..> ListaHonesta : estado provado
    Usuario "1" --> "1" ContaUnica : usa todo dia
    ContaUnica --> Elevacao : aprova com senha
    Programa ..> Elevacao : nunca pede nem recebe
```

## 13. Atributos de qualidade (o que "grande porte" significa aqui)

| Atributo | Como se prova |
|---|---|
| Simplicidade | usuário comum instala/entras/usa sem terminal (aceite e2e); super leigo instala `.deb` só com Instalar → Pronto!/Abrir agora, zero jargão (RF-58/RNF-16) |
| Leveza | ISO sem base Linux; base mínima só no 1º uso, compartilhada, dormindo sem gastar memória; desinstalar devolve o espaço — tudo medido (RNF-15) |
| Privacidade | programa de teste não lê a home oficial (teste do Guardião) |
| Segurança de conta | dia a dia sem admin; elevação só da ação com frase simples; root sem login direto; programa sem admin (RF-59…RF-62) |
| Suporte do fabricante | inventário base/camada/módulos/remendos; hash oficial como regra e divergência só inventariada (D-23) |
| Fork suave (sistema derivado) | mudança complexa classificada por degrau; troca de base com reaplicação e teste automático verde (RF-69/RF-70) |
| Honestidade | lista Linux só com o provado; limitações no README |
| Reversibilidade | atualização que falha volta atrás sem perder a home |
| Aprendizagem | cada peça explicável pelo criador; código e docs didáticos |

## 14. Matriz de viabilidade honesta — o que dá sem virar fork

> Definida a pedido do criador em 2026-12-28, **antes de implementar mais**:
> o projeto conceitual só promete o que conseguimos entregar **sem virar
> fork divergente** do FreeBSD oficial: camada primeiro, módulo separado nas
> portas oficiais depois, contribuição ao fabricante quando genérico e
> remendo mínimo isolado só quando inevitável (D-23).
> Classificação usada em toda a matriz:
>
> - **✅ Só nossa camada** — possível com configuração oficial, pacotes
>   oficiais e programa nosso por cima. Não exige tocar na base.
> - **⚠️ Possível com limite** — dá para fazer a experiência, mas existe um
>   teto real (hardware, firmware, compatibilidade ou desempenho) que tem
>   de ser dito ao usuário, nunca escondido.
> - **⛔ Não possível sem o fabricante / sem virar fork** — fora do nosso
>   alcance; alternativa honesta é avisar, contornar pela camada/módulo,
>   contribuir ao FreeBSD ou, só se inevitável, remendo mínimo isolado e
>   inventariado (RN-04/RN-12), nunca remendo espalhado por conta própria.

### 14.1 A fronteira no tempo: quem manda em cada segundo

```mermaid
flowchart LR
    A["Firmware da máquina<br/>logo do fabricante<br/>⛔ fora do nosso controle"] --> B["Bootloader oficial<br/>configuração nossa<br/>⚠️ janela curta"]
    B --> C["Kernel + base oficiais<br/>logs silenciados por configuração<br/>✅ nossa camada assume a tela"]
    C --> D["Login, desktop, programas<br/>✅ tudo nossa camada"]
```

Leitura: a promessa "simples como o Windows" vale **do momento em que o
sistema assume em diante**. Antes disso manda o firmware do fabricante —
nem o Windows esconde essa parte. A janela do bootloader oficial é curta e
configurável (menu desligado, espera mínima, console mudo), mas não é zero
absoluto e não vira animação nossa sem trocar o bootloader, o que D1 proíbe.

### 14.2 Matriz por recurso

| Recurso | Classe | Como / por quê (evidência) | Limite honesto | Alternativa / decisão recomendada |
|---|---|---|---|---|
| **Instalador gráfico tipo Windows** (próximo, próximo, concluir) | ✅ Só nossa camada | O instalador oficial `bsdinstall` é em modo texto e roteirizável por alvos separados (etapa 2, §2.7); o nosso é um programa gráfico da camada sobre as ferramentas oficiais de particionamento/instalação. Não alteramos o instalador do fabricante: simplesmente não o usamos como interface. | Precisa de vídeo/teclado/mouse funcionando no ambiente de instalação; em hardware sem driver gráfico, a tela pode cair para modo básico. | Instalador nosso em tela cheia; se o gráfico falhar, caminho de reserva simples e aviso claro — nunca terminal para o usuário comum (RI-03). |
| **Boot silencioso** (nenhum log visível) | ✅ Só nossa camada | `boot_mute` suprime a saída do console do kernel e é variável oficial do carregador (etapa 2, §2.3); `rc_startmsgs`/`rc_info` calam os serviços; menu e espera são configuração do `loader`. | Silenciar não é o mesmo que animar: a abertura bonita começa quando a nossa camada assume a tela. | Configuração oficial + tela própria assim que possível; critério RF-07 gravado em VM. |
| **Logo animado na abertura** | ⚠️ Possível com limite | A animação é arte e programa nossos, exibidos pela camada depois que a base sobe o suficiente para desenhar. O carregador oficial não tem animação estilo Windows de fábrica (etapa 2, §2.3). | Os primeiros instantes (firmware + janela do carregador) não têm a nossa animação. Prometer "logo desde o botão de ligar" seria falso. | Logo animado da nossa camada o mais cedo que a base permitir; medir e registrar esse tempo em hardware de referência. |
| **Esc mostra detalhes / Esc volta** | ⚠️ Possível com limite | Durante a nossa tela de abertura, a tecla é nossa: alternamos logo ↔ mensagens reais registradas. Antes disso, quem lê o teclado é o firmware/carregador oficial. | Esc nos primeiríssimos instantes pode abrir menu do firmware ou do carregador, fora do nosso controle. | Esc vale na abertura da camada (UC-08/RF-08); documentar que Esc muito cedo é da máquina, não do P4UOS. |
| **Login gráfico simples** | ✅ Só nossa camada | O Handbook instrui pacotes oficiais; o gerenciador de login preferido do KDE é o SDDM, instalado por `pkg` e ligado no `rc.conf` (etapa 2, §2.2), já com correções para iniciar **sob KWin Wayland**. Tema e textos são nossos. | Depende do driver gráfico suportado; sem ele, modo básico. Login em sessão X11 não existe mais no Plasma 6.8. | SDDM sob KWin Wayland com tema próprio roxo/preto, arte nossa, sem copiar tela de terceiros (RI-10, RF-68). |
| **Desktop KDE limpo** | ✅ Só nossa camada | KDE Plasma é ambiente suportado por pacote oficial, inclusive instalação mínima (etapa 2, §2.2); o **Plasma 6.8.4 é exclusivo Wayland** (6.7 foi o último com sessão X11). Perfil, barra, ícones e programas são seleção e configuração nossas. | KDE é pesado para máquina muito fraca; efeitos dependem da GPU suportada. **Sessão X11 não é entregável** pelo pacote oficial — programa X11 roda via Xwayland. | Instalação mínima + perfil nosso em **sessão Wayland desde o nascimento**; efeitos desligados por padrão em hardware fraco; Xwayland testado na lista honesta (tela/GPU/captura). |
| **Dois cliques abre tudo** | ✅ Só nossa camada | Associações de arquivo, ícones e menu são configuração do perfil KDE (M6). | Arquivo de tipo desconhecido continua desconhecido; programa que não funciona isolado segue a regra do Guardião. | Um programa certo por tipo comum (RF-12); tipo desconhecido explica em linguagem simples. |
| **Sem loja de instalação (D-29)** | ✅ Só nossa camada | Decisão do criador: sem tempo de manter loja/catálogo/servidor/curadoria. Programas de fábrica dos pacotes oficiais (`pkg`/pkgbase); resto por dois cliques da fonte oficial, isolado (M7/M8). | Descobrir programa é fora do sistema (site oficial de quem faz); não prometemos catálogo nosso. | M3 só seleção de fábrica versionada; instalação por dois cliques; lista honesta decide o que é anunciado (RF-18/RF-39/RF-75). |
| **Atualização simples com volta atrás** | ✅ Só nossa camada | O **pkgbase** (base empacotada) é o **método de instalação recomendado** do fabricante na 15.2 (etapa 2, §2.1): base e programas atualizam pelo mesmo `pkg`. Ambientes de boot ZFS (`bectl`) são clones inicializáveis que preservam o sistema anterior e são selecionáveis no carregador. Nossa parte é a janela simples e a ordem segura: **ponto de volta ZFS → base+pacotes juntos pelo pkgbase → confirmar**. `freebsd-update` fica só como transição registrada. | Volta atrás exige ZFS com ambientes de boot configurados; disco cheio limita quantos pontos cabem. | Instalador (M2) instala por pkgbase e cria ZFS com ambientes de boot por padrão; atualizador (M4) nunca atualiza base sem pacotes (módulo gráfico casa com o kernel, etapa 2, §2.8) nem sem ponto de volta (RF-67). |
| **Home isolada: cópia da estrutura sem o sensível** | ✅ Só nossa camada | Peças oficiais existem: datasets/snapshots ZFS por programa e jails/contêineres para isolar processo e rede (etapa 2, §2.5). A cópia filtrada pela lista de sensíveis, a sincronização escolhida e o Guardião são desenho nosso (RF-47). | Programa que espera a home inteira, fala com outro programa ou precisa de rede/som/câmera pode estranhar; cópia de arquivos grandes custa tempo/espaço. Níveis de confiança e portas futuras são decisão do usuário, nada em silêncio. | Temporária por padrão, permanente opcional, sincronizar tudo/parte antes de destruir; teste de vazamento a cada entrega (RF-29…RF-35). |
| **Linux por VM invisível (.deb, dois cliques)** | ⚠️ Possível com limite | Linux de verdade dentro de VM invisível sobre a base oficial do fork suave: base Debian compartilhada dormindo, contêiner isolado por aplicação, dependências instaladas dentro do contêiner; sem loja. Linuxulator pode ser caminho leve complementar. | Custo honesto mitigado pela estratégia de leveza (D-17/RNF-15): base **mínima**, **baixada só no primeiro uso**, **compartilhada** entre contêineres, **dormindo e liberando memória**, **compressão/deduplicação** e **limpeza automática**; resta primeira abertura/baixa da base poder demorar, GPU pesada/jogo e hardware especial sofrerem e pacote quebrado ser possível. Nunca prometer "todo pacote do mundo". | Janela super leiga nome/desenho/**Instalar** → barra com frases de gente → **Pronto!**/**Abrir agora** e ícone, zero jargão (RF-58); desinstalar remove o contêiner **devolvendo o espaço**, perguntando guardar arquivos; terminais avançados atrás de confirmação; **lista honesta testada**; limite explicado antes (RF-48…RF-52, RF-58, RNF-15/RNF-16, RI-05, RI-24). |
| **Programas selecionados, um de cada** | ✅ Só nossa camada | Seleção mínima de pacotes oficiais com justificativa registrada (RF-14…RF-20). | Programa favorito de alguém pode não ter pacote oficial ou não rodar isolado/Linux; entra por dois cliques da fonte oficial/lista honesta, não por promessa. | Um de cada para o dia a dia; o resto por dois cliques, sem loja. |
| **Hardware se resolve sozinho** | ⚠️ Possível com limite | Dentro do hardware suportado, detectar e configurar é camada nossa: pacotes oficiais de driver gráfico (`drm-kmod` casado com o kernel), Wi-Fi por chip, som, USB (etapa 2, §2.8). A lista oficial de hardware compatível da versão é a referência. | Chip sem driver do fabricante/comunidade não ganha driver por configuração. Wi-Fi/GPU/Bluetooth recentes são o risco principal. | Lista de hardware suportado/testado no README; instalador detecta e **avisa antes** (RF-04); fora da lista, resposta honesta, não surpresa. |
| **Driver para hardware não suportado** | ⛔ Não possível sem o fabricante | Driver é código de kernel; escrevê-lo ou remendar o kernel quebra D1/D2 e nos torna mantenedores. | — | Contribuir ao projeto FreeBSD ou esperar o suporte oficial (degraus RN-04); enquanto isso, avisar e, quando houver, modo de reserva (ex.: rede cabeada, vídeo básico). |
| **Secure Boot ligado, como sai da fábrica** | ⛔ Não possível só com a camada (hoje) | A Fundação FreeBSD documenta que, no processo regular (`boot1.efi` → `loader.efi` → kernel), não há verificação criptográfica entre as etapas; o método descrito combina carregador+kernel num objeto único assinado com chaves próprias, o que altera a forma da base e exige cadastrar chaves na máquina. Isso não é "só configuração" nem vem pronto para o usuário comum. | Máquina com Secure Boot ligado pode recusar a ISO/instalação não assinada por autoridade reconhecida. | Decisão recomendada: declarar o limite no guia de teste/instalação (desligar o Secure Boot ou cadastrar chave, com passo a passo), acompanhar o suporte oficial e só prometer quando o fabricante entregar caminho pronto. Nunca esconder (RI-17). |
| **Assinatura reconhecida de fábrica** (ISO que qualquer PC aceita sem mexer na BIOS) | ⛔ Não possível sem processo externo | Assinatura reconhecida depende de autoridade de certificação/programa de assinatura e de chaves cadastradas nos firmwares — não é algo que a camada produza sozinha. | Custo, processo e manutenção de chaves fora do escopo de aprendizado atual. | SHA256 publicado para conferir a ISO (integridade), sem fingir que isso é assinatura de Secure Boot. Reavaliar só se o projeto mudar de natureza, com aprovação do criador. |
| **Esconder a tela inicial do firmware** (logo do fabricante, mensagens da máquina) | ⛔ Não possível sem o fabricante da máquina | Quem desenha antes do sistema é o firmware do computador; nenhum sistema operacional controla isso, nem o Windows. | Algumas máquinas permitem trocar/ocultar o logo nas opções do firmware, uma a uma, manualmente. | Não prometer; documentar como parte da máquina, fora do P4UOS (RI-19). |
| **Desempenho igual ou melhor que Windows em tudo** | ⚠️ Possível com limite | Base enxuta, poucos programas e perfil limpo ajudam; KDE e home isolada têm custo, e driver gráfico/Wi-Fi mandam no resultado real. | Emulação de teste sem aceleração e hardware fraco distorcem qualquer número; programa Linux/isolado pode ser mais lento. | Medir em hardware de referência suportado e publicar os tempos (RNF-12); prometer só o medido. |
| **Suspender, bateria, impressora, Bluetooth, câmera** | ⚠️ Possível com limite | São serviços e drivers oficiais configuráveis pela camada quando o hardware é suportado. | Cada modelo é um caso: suspensão e Bluetooth em notebook recente são historicamente os pontos fracos fora do Windows. | Entrar na lista honesta de hardware, testados modelo a modelo; botão visível só para o que foi provado (RF-13/RF-23). |
| **Atualizar sem nunca reiniciar / sem nunca quebrar** | ⛔ Não possível prometer | Troca de kernel/base exige reiniciar para valer; qualquer atualização pode falhar. O que existe oficialmente é o ponto de volta (ambientes de boot). | — | Prometer o que dá: aviso simples, ponto de volta antes, volta atrás em poucos cliques (RF-36/RF-37). Nunca "nunca quebra". |
| **Contas do usuário comum (uma conta, elevação curta, root trancado)** | ✅ Só nossa camada | Conta comum, grupos/permissões e elevação com senha são mecanismos oficiais da base configurados pela camada (M1/M2/M6); janela de frase simples é nossa. Programa isolado sem admin sai do isolamento (Guardião/contêiner). | Senha fraca e aprovação sem ler continuam risco; recuperação de senha esquecida é guiada e limitada, sem atalho milagroso. | Foco inicial no usuário comum (D-18): uma conta, elevação só da ação, `root` sem login direto, família opcional com cofres separados (RF-59…RF-63, circuito 09). |
| **Empresa (regras, aprovação remota, cadastro central)** | ⚠️ Possível com limite — **futuro, fora do escopo inicial** | Peças oficiais de contas/permissões existem, mas regra central, aprovação remota e cadastro único são produto próprio a desenhar e provar. | Pesaria no desenho simples do usuário comum se entrasse agora. | Registrado no circuito 09; só entra como decisão/entrega próprias aprovadas pelo criador, sem complicar a conta única. |
| **Mudança complexa própria em fork suave** | ⚠️ Possível com limite | Camada **M1 — Configuração** a **M8 — Wine invisível** e módulos separados nas portas oficiais permitem identidade/complexidade próprias mantendo kernel/base do fabricante; correção oficial troca a base e reaplica as peças. | Módulo precisa ser recompilado/testado a cada base; remendo excepcional cria manutenção enquanto existir. | Ordem obrigatória camada → módulo separado → contribuir ao fabricante → remendo mínimo isolado inevitável com dono/teste/revisão/plano de saída; teste automático a cada base e publicação só verde (RF-69/RF-70, modelo em `docs/arquitetura/modelo-sistema-proprio.md`). |
| **Programa Windows por Wine invisível (.exe/.msi, dois cliques)** | ⚠️ Possível com limite | Wine escondido na camada, configurado de fábrica: instala isolado no contêiner da aplicação, cria ícone, nenhuma tela/erro do Wine para leigo; a janela roda via **Xwayland** na sessão Wayland do M6. VM Windows invisível daria compatibilidade quase total, mas **só com licença do próprio usuário**. | Compatibilidade do Wine é parcial (jogo pesado, driver/serviço interno, anticópia tendem a falhar); **nunca distribuir Windows/Microsoft**; compartilhamento de tela, GPU e captura via Xwayland são pontos sensíveis. | Dois cliques instala e abre; lista honesta barra antes com mensagem simples e inclui o **teste de Xwayland** (tela/GPU/captura); terminal avançado atrás de confirmação (RF-53…RF-57, RF-68, RI-22/RI-23/RI-27). |

> **Plano em partes (2026-12-28):** instalador nosso sobre ferramentas
> oficiais → bootloader amigável sobre o oficial → kernel configurado/módulos separados,
> base completa e oficial, sem suporte nosso à base — detalhe na
> [etapa 7, seção 2.1](etapa-07-planejamento.md).

### 14.3 Decisões recomendadas que saem da matriz

1. **A promessa pública é a da fronteira:** "da tela do instalador e do
   login em diante, simples como o Windows" — firmware e primeiros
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
   Wayland; X11/Wine via Xwayland testado). Base 15.2 com suporte até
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
> D24: matriz e decisões acima seguem o modelo de fork suave (sistema derivado).

> **Bootloader amigável (D-24):** firmware pode aparecer primeiro; depois
> logo animada silenciosa, Esc com detalhes/menu simples, recuperação
> visível e passagem limpa ao login. Arte atual:
> `assets/conceito/bootloader-amigavel-v1.png`; circuito atual:
> `assets/conceito/circuito-completo-v4.png`. Artes anteriores ficam
> preservadas como histórico, nunca substituídas.

> **Base Linux vivas e seguras (D-25):** ISO/base correta Debian de origem oficial verificada, vigilância de nova versão/correção crítica, reconstrução com ponto de volta e contêineres preservados/migrados; nunca VM velha vulnerável esquecida.

**Defesa em camadas contra vírus (D30/RF-74):** mesmo com o leigo instalando, o vírus nasce preso na caixa isolada, sem cofre/admin/base lacrada; desinstalar remove contêiner e vírus junto; elevação só no momento certo; ponto de volta limpo; atualização oficial rápida. Limite honesto na matriz: **impossível absoluto não existe**, isolamento não é antivírus.
