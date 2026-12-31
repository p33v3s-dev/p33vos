# Circuito do instalador — M2, Instalador

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** instalar é clicar, responder o básico e esperar a barrinha; o motor oficial faz o trabalho perigoso.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Telas guiadas simples e guiado: cara nossa do zero, motor oficial por baixo.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Instalar só por interface gráfica, ritmo próximo/próximo/concluir, sem
terminal e sem pergunta técnica. O instalador é **programa nosso** sobre
ferramentas oficiais: particionar, formatar, instalar a base **por
pkgbase** (sistema base empacotado, método recomendado do fabricante na
15.2 — D23/RF-67) e configurar o boot são operações do motor oficial — reinventá-las seria o caminho para
apagar o disco errado. Ao criar o usuário, já deixa a home oficial como
cofre e o Guardião configurado, sem a pessoa precisar saber que existe.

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
flowchart LR
    A["Idioma e teclado"] --> B["Disco<br/>aviso claro do que será apagado"]
    B --> C["Usuário e senha"]
    C --> D["Instala base oficial<br/>por pkgbase (recomendado)"]
    D --> E["Aplica a camada M1–M8<br/>com VM Debian pronta de fábrica"]
    E --> F["Reinicia no login Wayland<br/>do sistema instalado"]
    B -.->|cancelar antes de escrever| Z["Nada muda no disco"]
```

## Passo a passo

1. Idioma/teclado e rede em linguagem simples — só o necessário. Rede é
   opcional quando a mídia já traz o sistema; sem rede, o instalador diz o
   que continua possível e o que só será baixado depois, sem travar a pessoa.
2. **Conferência antes de apagar:** disco reconhecido, espaço suficiente,
   saúde/leitura básica e hardware essencial são conferidos antes da
   confirmação. Escolha do disco mostra **aviso antes de apagar**: qual
   disco, tamanho e o que será perdido; confirmação clara, com cancelar
   visível. Cancelar aqui não altera nada.
3. Avisos de fronteira antes do ponto de não retorno: hardware sem
   suporte conhecido e Secure Boot são avisados **antes** de concluir.
4. **Uma conta só** (nome e senha definidos pela pessoa, nunca senha
   guardada por nós): comum no dia a dia e autorizada a aprovar
   administrador só no momento certo; `root` nasce trancado, sem login
   direto (circuito [09](09-contas-e-seguranca.md)).
5. Base oficial instalada **por pkgbase** (caminho principal;
   `freebsd-update` não é caminho de instalação nova), com ZFS e ambientes
   de boot por padrão para o ponto de volta das atualizações; depois a
   camada aplicada de forma idempotente (**M1–M8**). M7 entra só como
   mecanismo/configuração: a VM/base Debian mínima verificada já vem junto na mídia e é instalada pronta de fábrica (D42), para o primeiro `.deb` não esperar baixar; o incremento inicial é enxuto (cerca de 220–330 MiB de referência, D45) e medido por entrega.
6. Reinicia e cai na tela de login gráfica (**SDDM sob KWin Wayland**),
   pronta, sem pós-configuração.

## Falhas e volta atrás

Erro vira mensagem em linguagem simples, com detalhe técnico guardado para
quem quiser ver. Antes de escrever no disco, tudo é cancelável sem efeito.
Depois do ponto de não retorno, falha de energia/disco/pacote nunca deixa
“meio sistema” dado como pronto: ao reabrir o instalador, ele reconhece a
tentativa incompleta e oferece **tentar de novo do zero no mesmo disco** ou
cancelar, explicando que a instalação anterior não foi concluída. Sucesso só
é declarado após conferir boot/login do sistema instalado ou, quando isso
exigir reiniciar, após a primeira entrada confirmada (circuito 01).

## Contratos e o que nunca pode

- Nunca instalar por texto/terminal como caminho do usuário comum.
- Nunca apagar disco sem aviso e confirmação claros.
- Nunca alterar binário da base; instalar é pelo caminho oficial
  recomendado (**pkgbase**), nunca apresentando `freebsd-update` como
  caminho principal (RI-27).

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-01…RF-06, RF-24, RF-59, RF-61, RF-67, RF-80; UC-02, UC-11; CU-01, CU-14, CU-22; avisos RI-19…RI-22, RI-25, RI-27 | instalar em disco virtual por pkgbase do início ao login Wayland sem terminal; cancelar na tela do disco não altera o disco; capturas de todas as telas |

## Sequência da instalação

```mermaid
sequenceDiagram
    actor U as Pessoa
    participant I as Instalador nosso (cara)
    participant O as Ferramentas oficiais (motor)
    U->>I: idioma, disco, conta única e senha
    I-->>U: aviso antes de apagar, confirmar
    I->>O: particionar, instalar base oficial por pkgbase, configurar boot
    O-->>I: base pronta, root trancado
    I->>I: aplica camada e Guardião
    I-->>U: reinicia no login Wayland, pronto para usar
```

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

## Debian já na instalação e atualização automática (D42/RF-80)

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
