# Circuito de contas e segurança — usuário comum primeiro (M1, Configuração · M2, Instalador · M6, Perfil KDE)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** uma conta comum para o dia a dia, senha só no momento certo e programa sem poder de chefe.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisão D19 no `AGENTS.md`,
> D-18 na etapa 1): **foco inicial no usuário comum**; família é opção e
> empresa é futuro registrado, fora do escopo inicial.
> Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-59…RF-63 na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

A pessoa usa **uma conta só para tudo**, do jeito familiar, sem
viver com poder de administrador aberto. Na instalação ela cria nome e
senha; no dia a dia a conta é **comum** — navegar, abrir programa e salvar
arquivo não mexem no sistema. Quando uma ação precisa de poder de
administrador, o sistema pede a senha **só naquele momento**, dizendo em
frase simples o que vai acontecer, na **sessão Wayland** do M6 — Perfil
KDE (login SDDM sob KWin Wayland; D23/RF-68) e fora do alcance de qualquer
programa isolado. Digitou, fez, e o poder acaba na hora.

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](03-home-isolada-guardiao.md) · [04 sincronização](04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](08-compatibilidade.md) |


## Diagrama

```mermaid
flowchart TB
    I["Instalador cria<br/>uma conta: nome + senha"] --> C["Conta comum<br/>uso diário sem poder admin"]
    C --> U["Usar: dois cliques,<br/>arquivos, programas isolados"]
    C --> A{"Ação precisa de<br/>administrador?"}
    A -->|não| U
    A -->|sim| P["Janela do sistema:<br/>frase simples + senha"]
    P -->|senha certa| E["Poder só para<br/>esta ação"]
    E --> F["Ação termina:<br/>poder acaba na hora"]
    F --> C
    P -->|cancelar / senha errada| C
    R["Root (chefe do sistema)<br/>trancado, sem login direto"] -.->|ninguém entra como chefe| C
    G["Programa isolado"] -.->|sem poder admin,<br/>não pede senha| P
```

## Passo a passo (pessoa comum)

1. **Instalação:** a pessoa cria **uma conta só** (nome e senha), sem
   precisar entender “administrador” e “comum”. Por trás, a conta nasce
   comum no dia a dia e autorizada a aprovar ações de administrador com a
   própria senha.
2. **Uso diário:** entrar, navegar, abrir programa e salvar arquivo
   acontecem **sem poder de administrador** e sem pedido de senha.
3. **Momento certo:** atualizar o sistema ou mudar configuração do sistema
   abre uma janelinha **do sistema** com frase
   simples — por exemplo, “Para atualizar o sistema, digite sua senha” —
   e botões claros de confirmar e cancelar.
4. **Poder curto:** a senha libera **só aquela ação**. Terminou, o poder
   acaba; nada de sessão de administrador aberta esperando o próximo
   programa. Cancelar ou errar a senha não faz a ação e não quebra nada.
5. **Programa nunca manda:** programa isolado roda **sem poder de
   administrador**, não desenha a janela de senha e não pede elevação por
   conta própria. Quem pergunta é sempre o sistema, fora do alcance dele.

## Root trancado

O usuário chefe do FreeBSD (`root`) fica **trancado, sem login direto** —
nem na tela gráfica, nem em terminal comum, nem de longe pela rede. Ninguém
entra como chefe, nem por engano. Recuperação de emergência é caminho
guiado e registrado do sistema (instalador/mídia de recuperação e ponto de
volta), nunca “entrar como root” no uso normal.

## Família (opcional)

Quem quiser pode criar **contas separadas para a família**, cada uma com
seu cofre: uma pessoa não enxerga os arquivos da outra e programa continua
isolado. Só a conta designada aprova administrador; as demais são comuns
sem elevação. É opção de casa, não obrigação — a conta única continua o
caminho principal.

## Empresa: futuro registrado, fora do escopo inicial

Registrado para não se perder, **sem pesar no desenho de agora**: conta de
cada funcionário com cofre separado; regras da empresa (programas, pacote
de fora, rede, pendrive, impressão) definidas uma vez; aprovação de
administrador pelo setor de informática, inclusive remota; cadastro
central opcional para criar/desligar acesso em um lugar só; suporte pelo
terminal específico atrás de confirmação, com registro, sem abrir o cofre
pessoal; máquina compartilhada sem rastro entre pessoas. Nada disso entra
no escopo inicial nem complica a conta única do usuário comum; quando for
a vez, entra como decisão e entrega próprias, aprovadas pelo criador.

## Falhas e volta atrás

- Senha errada ou cancelar: a ação não acontece, o sistema segue comum e
  usável, sem castigo nem tela técnica.
- Programa pedindo poder: recusado por desenho — ele não tem canal para
  pedir elevação nem para fingir a janela do sistema.
- Esqueceu a senha: recuperação guiada pela porta oficial, sem atalho que
  entregue a máquina a quem estiver na frente dela; o limite é declarado
  no manual, sem promessa milagrosa. Se houver criptografia de disco com
  chave ligada à senha, a recuperação precisa dizer antes o que pode ser
  irrecuperável, sem prometer abrir cofre sem a chave.
- Elevação comum não é porta do especialista: aprovar uma ação do sistema
  não autoriza instalar programa na casca. Essa escrita continua exigindo o
  caminho técnico deliberado, aviso de risco, registro e ponto de volta
  da seção D38; terminal do sistema também não contorna essa regra.
- Família: caixas, contêineres, histórico de sincronização e ícones são por
  conta; trocar de conta bloqueia a anterior e não entrega janela, arquivo
  nem poder de elevação de uma pessoa para outra.
- Limite honesto: conta comum + elevação curta + isolamento reduzem o
  estrago, mas não são antivírus nem cofre absoluto — senha fraca e
  aprovação sem ler continuam risco, e a janela precisa deixar isso claro
  sem assustar.

## Contratos e o que nunca pode

- Nunca conta de administrador aberta no dia a dia, nem elevação silenciosa
  ou permanente.
- Nunca login direto como `root` no uso normal.
- Nunca programa isolado com poder de administrador, desenhando pedido de
  senha ou alcançando a home oficial.
- Nunca empresa complicando o escopo inicial do usuário comum.
- Nunca guardar a senha da pessoa: quem confere é o mecanismo oficial da
  base; nenhum módulo nosso armazena senha.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-59…RF-63; RNF-17; RI-25; UC-11; CU-14, CU-15 | instalar criando uma conta e usar sem senha no dia a dia; ação admin pede senha com frase simples e o poder acaba ao terminar; cancelar/senha errada não faz a ação; login direto como root recusado; programa isolado sem admin e sem canal de elevação; conta de família não vê cofre da outra nem eleva sem designação; escopo inicial sem telas de empresa |

## Sequência da elevação

```mermaid
sequenceDiagram
    actor U as Pessoa (conta comum)
    participant S as Janela do sistema
    participant A as Ação de administrador
    participant P as Programa isolado
    U->>S: pede ação do sistema
    S-->>U: frase simples do que vai acontecer
    alt senha certa
        U->>S: senha
        S->>A: libera só esta ação
        A-->>U: feito, poder acabou
    else cancelar ou errar
        S-->>U: nada foi feito
    end
    P--xS: sem admin, não finge este pedido
```

## Defesa em camadas contra vírus (D30/RF-74)

Mesmo que a pessoa leiga instale um vírus, ele **nasce preso**: programa de
fora roda na caixa/contêiner dele, sem enxergar a home oficial, sem poder
de administrador e sem alterar kernel, bootloader ou base lacrada. O
estrago fica dentro do contêiner; **desinstalar remove o contêiner e o
vírus junto**, sem resto. A elevação continua só no momento certo, em
janela do sistema que programa nenhum desenha nem pede. Há **ponto de
volta limpo** automático, com volta em um clique sem perder o cofre, e
**atualização oficial rápida** fechando brecha sem esperar peça nossa.

Limite honesto: **impossível absoluto não existe** e isolamento **não é
antivírus**. Arquivo que a pessoa aprova sincronizar para o cofre é decisão
dela; a promessa do desenho é vírus preso sem comprometer o sistema.

```mermaid
flowchart TB
    L["Pessoa leiga instala<br/>programa de fora"] --> C["Contêiner/caixa isolada<br/>sem home oficial, sem admin"]
    C -.->|"não alcança"| H[("Home oficial — cofre")]
    C -.->|"não altera"| B["Base lacrada<br/>kernel/bootloader/base oficiais"]
    C --> D["Desinstalar remove<br/>contêiner e vírus junto"]
    P["Ponto de volta limpo"] -->|"volta em um clique"| S["Sistema íntegro"]
    U["Atualização oficial rápida"] -->|"fecha brecha"| B
```

Rastreabilidade D30: RF-74, RNF-21, RI-32, CU-17, ADR-015, R-16; prova com
programa malicioso simulado contido, removido inteiro e volta ao ponto
limpo preservando o cofre.

## Porta do especialista: base é casca lacrada (D38/RF-77)

A base FreeBSD oficial é **apenas a casca do sistema, lacrada**. O
**usuário comum não instala nada nela**: programa de fábrica, `.deb` e
`.exe`/`.msi` rodam **isolados por cima** (M3 — Programas,
M5 — Guardião, M7 — Linux invisível, M8 — Compatibilidade isolada), então
vírus instalado por engano fica preso na caixa e **nunca toca a casca**.

Instalar na base é possível só para **pessoa experiente**, pela **porta do
especialista**: caminho **técnico e deliberado**, de quem sabe o que está
fazendo e entende onde fica a brecha, exigindo **ação humana consciente**
que **nenhum programa ou vírus explora sozinho**. O usuário comum só
colocaria algo na casca se pesquisasse de propósito como forçar essa porta.

Antes de qualquer instalação na base, o sistema mostra **mensagem clara**
dizendo o que vai acontecer e o risco, com **cancelar visível**. **Sem
confirmação expressa, nada entra.** O que entrar fica **registrado**, com
**ponto de volta** criado antes; atualização oficial continua trocando a
casca e reaplicando peças testadas (D24).

```mermaid
flowchart TB
    U["Usuário comum"] --> I["Tudo isolado por cima<br/>M3/M5 · M7 Debian · M8 compatibilidade"]
    I -.->|"não instala, não toca"| B["Base FreeBSD<br/>casca lacrada"]
    E["Pessoa experiente"] --> P["Porta do especialista<br/>caminho técnico deliberado"]
    P --> M{"Mensagem clara do sistema<br/>risco + cancelar visível"}
    M -->|"cancelar"| N["Nada entra<br/>nada muda"]
    M -->|"confirmação expressa"| R["Registro + ponto de volta"]
    R --> B
    V["Programa / vírus"] -.->|"não explora sozinho"| P
```

Rastreabilidade D38: RF-77, RI-35, CU-19, ADR-017, R-18; prova com roteiro
comum sem escrita na casca, roteiro especialista com cancelar sem efeito e
confirmar com registro/ponto de volta, e programa de teste incapaz de
disparar a porta sozinho.

## ZFS resiliente neste circuito (D39/RF-78)

**ZFS resiliente como grande diferencial (D39/RF-78):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.
```mermaid
flowchart LR
    G["Gravar"] --> N["Novo estado<br/>sem sobrescrever o bom"]
    N --> C{"Completou<br/>e conferiu?"}
    C -->|"sim"| A["Estado íntegro atual"]
    C -->|"energia caiu"| U["Último estado<br/>íntegro confirmado"]
    A --> P["Ponto de volta<br/>antes de risco"]
    P --> V["Voltar sem<br/>perder o cofre"]
```

## Ambiente gráfico único e original neste circuito (D40/RF-79)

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

## Atualizar sem senha sem abrir poder (D42/RF-80)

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

## Ícone discreto de atualização neste circuito (D43/RF-81)

**Ícone discreto de atualização (D43/RF-81):** durante a atualização automática (D42), aparece **um único ícone ao lado do relógio** na barra, para a pessoa saber que eventual lentidão de rede ou desempenho vem da atualização — sem precisar abrir nada nem fazer nada. Ao começar, um **aviso rápido de poucos segundos** surge na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco**, sem botão obrigatório e sem interromper o trabalho; ele some sozinho. O ícone fica só enquanto atualiza e **desaparece ao terminar**; clicar nele é opcional e mostra só frase simples do estado, nunca palavra técnica, senha ou pedido de ação. Falha continua avisada depois, em frase simples, sem travar o uso (D42). Nada de janela no meio da tela, som ou insistência: ciência discreta, trabalho intacto.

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
