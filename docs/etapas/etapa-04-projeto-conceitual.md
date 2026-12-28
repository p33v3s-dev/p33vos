# Etapa 4 — Projeto conceitual

> Metodologia P33V3S, etapa 4 de 12. Entradas: ideia e objetivo (etapa 1),
> pesquisa (etapa 2) e requisitos/decisões do criador de 2026-12-24 (etapa 3,
> resumidos no [`AGENTS.md`](../../AGENTS.md), seção 2). Saída: o conceito do
> sistema — o que ele é, para quem, com que palavras e com que cara — antes de
> qualquer desenho técnico (etapa 5) ou tecnologia (etapa 6).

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
- proteger os arquivos do usuário de cada programa (home isolada).

Fora do domínio (não-objetivos): alterar kernel/bootloader, manter base
própria, suportar hardware que o FreeBSD oficial não suporta, prometer que
"roda tudo de Linux", copiar arte/marca de terceiros e vender produto.
É aprendizado público: popularizar o FreeBSD mostrando que ele pode ser
simples, e o criador usar em casa no futuro.

**A ideia central, numa imagem:** a base oficial é o prédio (estrutura,
encanamento, elétrica — intocados, com suporte do fabricante); a nossa camada
é o apartamento mobiliado e arrumado por cima dela. Quem mora não precisa
saber onde passa o cano; quem constrói não mexe na estrutura do prédio.

## 2. Atores

| Ator | Quem é | O que espera do sistema |
|------|--------|-------------------------|
| **Usuário comum** | Pessoa que usa computador no dia a dia e conhece o jeito Windows de usar | Ligar, entrar, dois cliques, tudo funcionando; nunca ver terminal nem mensagem assustadora |
| **O criador** | Dono do projeto; aprova escopo, testa artefato e autoriza publicar | Ver funcionando de verdade antes de publicar; aprender construindo; usar em casa no futuro |
| **Administrador da casa** | Quem instala e cuida do computador da família (pode ser o próprio usuário) | Instalador gráfico claro, atualização com um clique e volta atrás, senha definida na instalação |
| **Programa (aplicativo)** | Cada programa instalado, inclusive programas Linux | Rodar e guardar seus arquivos **na sua pasta isolada**, sem enxergar a home real |
| **Guardião da home isolada** | Componente nosso que vigia a fronteira entre programa e home real | Só deixar arquivo passar quando o usuário escolher, nos dois sentidos |
| **Projeto FreeBSD (fabricante da base)** | Mantenedor oficial do kernel, bootloader e base | Base usada como entregue; problema da base é reportável a ele |
| **Agente de IA / contribuidor** | Quem constrói seguindo o `AGENTS.md` | Especificação sem ambiguidade: decisões fechadas, proibições e critérios de aceite |

## 3. Glossário (as palavras do projeto, sem ambiguidade)

| Termo | Significado neste projeto |
|-------|---------------------------|
| **Base oficial** | O FreeBSD como o projeto FreeBSD entrega: kernel, bootloader e sistema-base, sem alteração nossa. |
| **Nossa camada** | Tudo o que é nosso e fica por cima da base: configuração, perfil KDE, instalador gráfico, loja, atualizador, Guardião e seleção de pacotes. |
| **Boot silencioso** | Ligar mostrando só o logo animado (arte própria). **Esc** mostra as mensagens reais de boot; Esc de novo volta ao logo. |
| **Desktop limpo** | KDE Plasma com perfil nosso: barra embaixo, iniciar, relógio, poucos ícones e poucos programas. |
| **Dois cliques** | Abrir programa/arquivo com dois cliques, como o usuário já conhece. |
| **Programas selecionados** | A lista curta e justificada de programas pré-instalados para o dia a dia (etapa 6). |
| **Compatibilidade Linux nativa** | A camada do próprio FreeBSD (Linuxulator) que roda programas Linux; vem **já configurada** por nós. |
| **Lista honesta** | Documento vivo do que funciona / funciona com ressalva / não funciona na camada Linux, provado em teste. |
| **Home real** | A pasta pessoal verdadeira do usuário, com os arquivos dele. Programa nenhum enxerga ela por padrão. |
| **Home isolada** | A pasta própria de cada programa, que para ele "parece" a home. É onde ele lê e grava. Nasce como cópia da estrutura da home real, sem o sensível. |
| **Cópia da estrutura** | O nascimento da home isolada (ajuste de 27/12/2026): pastas, configurações comuns, fontes, tema e idioma copiados da home real, filtrados pela lista de sensíveis. Cópia de verdade, não atalho. |
| **Lista de sensíveis** | O que nunca copia por padrão para a home isolada (documentos, fotos, senhas, chaves, histórico, arquivos pessoais): lista segura de fábrica, ajustável pelo usuário com registro. |
| **Guardião** | O componente que controla a fronteira home isolada ↔ home real e apresenta a janela de sincronização. |
| **Sincronização** | O ato explícito, escolhido pelo usuário, de levar arquivos escolhidos de um lado para o outro da fronteira. |
| **Loja** | A tela de instalar/remover programas com um clique, em linguagem de gente. |
| **Atualizador** | O componente que atualiza sistema e programas com um clique e sabe voltar atrás. |
| **ISO testável** | A imagem bootável de cada release, asset da release sem compactar, com SHA256 e guia de teste. |
| **Painel de teste** | Ambiente que roda a ISO de verdade (tela e controles) para o criador testar antes de publicar. |
| **P4UOS** | *Private for you OS* — “privado para você”: o nome do sistema, fechado pelo criador em 2026-12-28. **P**rivate = isolamento, **4U** = facilidade, **OS** integrado. |

## 4. Contexto (C4, nível 1): o sistema e o mundo ao redor

```mermaid
flowchart TB
    usuario["Usuário comum<br/>liga, entra, dois cliques"]
    criador["O criador<br/>aprova, testa, autoriza publicar"]
    subgraph sistema["P4UOS"]
        camada["Nossa camada<br/>configuração · perfil KDE · instalador gráfico<br/>loja · atualizador · Guardião da home isolada"]
        base["Base oficial FreeBSD — intocada<br/>kernel e bootloader originais"]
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
        uc4["UC-04 Instalar programa<br/>pela loja"]
        uc5["UC-05 Atualizar com<br/>um clique"]
        uc6["UC-06 Rodar programa Linux"]
        uc7["UC-07 Sincronizar arquivos<br/>com a home isolada"]
        uc8["UC-08 Ver detalhes do boot<br/>(Esc)"]
        uc9["UC-09 Voltar atrás<br/>após atualização ruim"]
    end
    u --> uc1 & uc3 & uc4 & uc6 & uc7 & uc8
    a --> uc2 & uc5 & uc9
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

**UC-04 — Instalar programa pela loja.** Fluxo: abrir a loja → buscar pelo
nome em linguagem de gente → um clique em "Instalar" → programa aparece no
menu/desktop, já com sua home isolada criada. Remover é o caminho inverso,
perguntando se apaga também a pasta isolada dele.

**UC-05 — Atualizar com um clique.** Fluxo: aviso discreto de atualização →
um clique → sistema e programas atualizam → se precisar reiniciar, avisa em
linguagem clara e volta pelo boot silencioso. A base continua sendo a oficial
atualizada pelos canais oficiais; nossa camada se atualiza junto, sem
reescrever a base.

**UC-06 — Rodar programa Linux.** Fluxo: programa Linux instalado pela loja
(ou entregue como arquivo, conforme a etapa 5) abre como qualquer outro,
pela compatibilidade nativa já configurada, também dentro de home isolada.
Se o programa está na parte "não funciona" da lista honesta, a loja diz isso
**antes** de instalar, em linguagem clara — nunca instala para quebrar depois.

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
   ícones (Arquivos, Navegador, Loja), barra embaixo com **Iniciar** e relógio.
4. **Sincronização da home isolada** — duas colunas ("Pasta do programa
   (isolada)" × "Sua home real (protegida)"), caixas de marcação por arquivo
   e botão **Sincronizar**. É a tela que torna o isolamento visível e simples.

![Circuito completo do sistema](../../assets/conceito/circuito-completo.png)

O circuito inteiro, do ligar ao atualizar: **firmware → boot silencioso →
login → desktop KDE limpo → programas isolados → loja/atualização**, e de
volta ao início ao reiniciar — tudo apoiado sobre a **base oficial FreeBSD
intocada**, com a compatibilidade Linux nativa já configurada e a lista
honesta ao lado. É este circuito que as etapas 5 e 6 detalham sem quebrar
nenhuma seta dele.

Regra de arte: esta imagem é o conceito aprovado a ser perseguido na
implementação ("visual idêntico ao conceito": arte real, fonte suave, nada de
desenho quadrado por código). Arte nova é arquivo novo com nome novo e link
no README; nunca se substitui arte existente.

## 8. O que esta etapa entrega para a próxima

- Domínio e não-objetivos fechados (seção 1) e atores nomeados (seção 2).
- Glossário único (seção 3): etapa 5 e 6 usam estas palavras com estes sentidos.
- Contexto C4 nível 1 (seção 4) e casos de uso UC-01…UC-09 (seção 5), que a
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
        M2[M2 Instalador] --- M3[M3 Loja]
        M4[M4 Atualizador] --- M5[M5 Guardião]
        M7[M7 Linux + lista honesta]
    end
    P4UOS --> B["Base oficial intocada"]
```

## 11. Casos de uso (diagramas)

```mermaid
flowchart LR
    U((Usuário)) --> UC1[UC-01 Ligar e entrar]
    U --> UC2[UC-02 Instalar por telas gráficas]
    U --> UC3[UC-03 Abrir programa com dois cliques]
    U --> UC4[UC-04 Instalar pela loja]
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
    Usuario "1" --> "1" HomeOficial : dona
    Programa "1" --> "1" HomeIsolada : roda dentro
    HomeIsolada ..> HomeOficial : nasce cópia sem o sensível
    Usuario --> Sincronizacao : aprova item a item
    Sincronizacao --> HomeOficial : única porta
    Programa ..> ListaHonesta : estado provado
```

## 13. Atributos de qualidade (o que "grande porte" significa aqui)

| Atributo | Como se prova |
|---|---|
| Simplicidade | usuário comum instala/entras/usa sem terminal (aceite e2e) |
| Privacidade | programa de teste não lê a home oficial (teste do Guardião) |
| Suporte do fabricante | hash kernel/bootloader igual ao oficial a cada entrega |
| Honestidade | lista Linux só com o provado; limitações no README |
| Reversibilidade | atualização que falha volta atrás sem perder a home |
| Aprendizagem | cada peça explicável pelo criador; código e docs didáticos |
