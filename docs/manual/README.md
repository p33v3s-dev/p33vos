# Manual do P33VOS — para pessoa leiga

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o manual para quem não sabe informática: o que é, como vai funcionar e o que não promete.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

![Imagem conceitual do P33VOS — as 4 telas](../../assets/conceito/conceito-p33vos-v4.png)

> Este manual explica o P33VOS em linguagem simples: o que ele é, como vai
> funcionar e o que ele **não** promete. É documento de especificação:
> o sistema só será criado depois que estiver tudo redondo e o criador
> aprovar. Onde algo ainda não existe, o manual diz que não existe.

## 1. O que é o P33VOS, em uma frase

**P33VOS** é o **codinome forte** do projeto: o nome oficial elegante ainda está em aberto e só fecha
depois da escolha do criador e da checagem formal de marca. É um sistema de desktop
simples para quem só quer usar, construído por cima do FreeBSD oficial, em fork suave,
com cada programa isolado da sua pasta pessoal.

Analogia: o FreeBSD oficial é o motor, feito e mantido pelo fabricante.
O P33VOS é o carro por cima: carroceria, painel, bancos e o cofre. Nós não
abrimos o motor para reinventá-lo — assim o suporte do fabricante continua
valendo. O P33VOS pode ter mudanças complexas próprias no carro e em peças
separadas encaixadas nas portas oficiais; se um ajuste mínimo for inevitável,
ele fica separado, anotado e testado a cada atualização. E usamos
os caminhos que o próprio fabricante recomenda hoje: a base instala e
atualiza por **pkgbase** (base e programas pelo mesmo gerenciador) e a tela
de entrada/desktop usa **Wayland**, a sessão atual do KDE — conferido nas
fontes oficiais em 2026-12-29, sem você precisar saber o que essas palavras
significam para usar.

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**, método recomendado) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](../circuitos/02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](../circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](../circuitos/06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](../circuitos/08-compatibilidade.md) |


## 2. Como vai ser usar (o desenho aprovado)

1. **Ligar**: aparece só o logo animado. Sem letras assustadoras.
   Apertando **Esc**, quem quiser vê as mensagens reais; Esc de novo volta.
2. **Instalar**: telas gráficas, próximo/próximo/concluir, do jeito familiar.
   A cara é nossa; por baixo, quem particiona e copia o sistema são as
   ferramentas oficiais — não reinventamos a parte perigosa.
3. **Entrar**: tela de login simples, com a **conta única** que você criou
   na instalação (nome e senha). No dia a dia ela é comum, sem poder de
   administrador aberto; quando algo precisa desse poder, o sistema pede
   sua senha só naquele momento, com frase simples, e o poder acaba ao
   terminar. Você não precisa de duas contas nem de saber o que é `root`
   (o chefe do sistema fica trancado, sem login direto).
4. **Usar**: desktop KDE limpo (sessão Wayland, a atual do KDE), barra
   embaixo, relógio, dois cliques abre. Programa antigo que espera a sessão
   anterior roda por uma ponte automática, testada antes de anunciar.
   Programa .exe/.msi nasce no caminho gráfico atual e, se precisar da
   ponte, o sistema troca sozinho e lembra da escolha — você nunca precisa
   saber nem escolher nada disso.
5. **Instalar programa (sem loja)**: você não precisa de loja nenhuma. Quer um programa .exe/.msi? Baixe do site oficial dele e clique duas vezes no `.exe`. Quer um do Linux Debian? Baixe do site oficial e clique duas vezes no `.deb`. O sistema instala isolado, sem palavra técnica — para a **pessoa comum confortável** (D31), sem precisar reaprender nada. No detalhe: dois cliques num `.deb` e aparece só o nome e o desenho do programa com um botão grande **Instalar**; barrinha com frases simples (“preparando”, “instalando”, “quase lá”), **Pronto!** e **Abrir agora**, com ícone criado (sem loja, sem terminal e sem palavra técnica). O sistema é leve: a base do `.deb` é mínima, já vem instalada pronta de fábrica, é compartilhada e dorme sem gastar memória. Desinstalar remove o contêiner do programa devolvendo o espaço, perguntando guardar os arquivos.
6. **Atualizar**: sozinho, sem senha nem clique — base, programas oficiais e Debian, com a correção
   oficial do fabricante e teste automático antes de entregar, pelo caminho
   recomendado do fabricante (pkgbase), com **ponto de volta criado antes**
   e volta atrás se algo der errado. A base atual (FreeBSD 15.2) tem
   suporte do fabricante até 30/09/2027; trocar para a próxima antes disso
   faz parte do plano, sem você precisar acompanhar datas.
7. **Programas Linux**: já configurados, com lista honesta do que funciona.
8. **Programas .exe/.msi**: dois cliques no `.exe`/`.msi` e o sistema instala
   isolado por trás — você nunca vê o Wine. Lista honesta do que funciona;
   esse sistema de verdade em VM só com a sua licença.

```mermaid
flowchart LR
    A["Ligar<br/>só o logo"] --> B["Entrar<br/>sua conta única"]
    B --> C["Dois cliques<br/>programa abre isolado"]
    C --> D{"Precisa de<br/>administrador?"}
    D -->|não| C
    D -->|sim| E["Senha com frase simples<br/>só para esta ação"]
    E --> C
```

## 3. A home isolada, explicada simples

Sua pasta pessoal é o **cofre**. Cada programa mora numa casa própria,
isolada: ele não enxerga seus documentos, fotos nem senhas.

Essa casa nasce como **cópia da estrutura** da sua pasta — mesmas pastas,
tema, idioma e configurações comuns — **sem o sensível**: documentos,
fotos, senhas, chaves e histórico nunca copiam por padrão.

Arquivo só atravessa entre a casa do programa e o cofre quando **você**
marca e aprova, na janela de sincronização. Nada atravessa escondido.

## 3.1 Família e empresa, sem complicar

Se quiser, cada pessoa da família pode ter sua conta e seu cofre, sem
enxergar os arquivos dos outros; só a conta escolhida aprova administrador.
Empresa — regras para todos os computadores, aprovação pelo setor de
informática, cadastro central — fica registrada como **futuro**: não entra
agora e não complica a vida de quem só quer usar em casa.

## 4. O que o P33VOS não faz (honestidade)

- Não altera kernel nem bootloader: hardware sem driver oficial continua
  sem driver — a gente avisa antes, não promete milagre.
- Não roda “tudo de Linux” nem “tudo em .exe/.msi”: existem listas honestas,
  programa a programa — incluindo o teste do caminho direto e da ponte automática
  (compartilhar tela, GPU e captura). O P33VOS nunca distribui sistema proprietário de terceiro.
- Não promete a sessão gráfica antiga (X11): o KDE atual é só Wayland, e é
  assim que o P33VOS nasce.
- Não esconde a tela inicial da máquina (firmware): isso é do hardware,
  nem sistema de terceiro esconde. Nossa promessa vale da tela do instalador em diante.
- Secure Boot de fábrica é limite declarado, com passo a passo.
- Home isolada reduz estrago, mas não é antivírus.

Detalhe completo na matriz de viabilidade da
[etapa 4 — projeto conceitual](../etapas/etapa-04-projeto-conceitual.md).

## 5. Para ler a fundo (ordem sugerida)

1. [Etapa 1 — ideia e objetivo](../etapas/etapa-01-ideia-e-objetivo.md)
2. [Etapa 2 — pesquisa](../etapas/etapa-02-pesquisa.md)
3. [Etapa 3 — requisitos](../etapas/etapa-03-requisitos.md)
4. [Etapa 4 — projeto conceitual](../etapas/etapa-04-projeto-conceitual.md) ✅ **versão atual aprovada em 2027-01-01 (D48), só o conceitual; criação ainda não**
5. [Etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md)
6. [Etapa 6 — projeto físico](../etapas/etapa-06-projeto-fisico.md)
7. [Etapa 7 — planejamento](../etapas/etapa-07-planejamento.md)
8. [Circuitos do projeto](../circuitos/README.md) e
   [home isolada em detalhe](../conceito/home-isolada.md)
9. [Mapa completo do projeto](../mapa-do-projeto.md): cada pasta e arquivo.

## 6. Estado atual, sem maquiagem

**Projeto conceitual atual aprovado pelo criador em 2027-01-01 (D48),
só o conceitual; criação ainda não.** Existe um MVP “liga e entra”
local, com boot provado em emulação, aguardando teste — ver
[entrega do MVP](../entregas/mvp-liga-e-entra/como-testar.md).
**Nenhuma implementação nova começa** antes do **“pode” separado** do
criador sobre as etapas 5–7.

## Para quem quer o padrão profissional inteiro

Riscos, qualidade e testes, segurança e privacidade, acessibilidade e idiomas, suporte e manutenção, versionamento e releases e rastreabilidade completa ficam em [governança e qualidade](../governanca-e-qualidade/README.md) — a parte de grande empresa do projeto, em linguagem clara. Como o sistema pode ser próprio sem virar cópia divergente da base: [modelo de fork suave (sistema derivado)](../arquitetura/modelo-sistema-proprio.md).

```mermaid
flowchart LR
    M["Manual para leigo"] --> G["Governança e qualidade"]
    G --> C["Circuitos 00–09"]
```

**Bootloader amigável:** ao ligar, a tela da máquina pode aparecer primeiro; depois vem a logo animada do P33VOS, sem textos técnicos. Apertar **Esc** mostra detalhes e um menu simples — Continuar, Ver detalhes, Voltar à versão anterior ou Desligar. Sem apertar nada, ele entra limpo na tela de login.

**Programas Linux sempre seguros:** a base invisível Debian vem da origem oficial verificada. Quando sair versão nova ou correção crítica, o P33VOS atualiza ou refaz essa base com ponto de volta, preserva seus programas e avisa em frase simples. Base velha e vulnerável nunca fica esquecida.

## E se eu instalar um vírus sem querer? (defesa em camadas, D30)

O programa de fora nasce preso na caixa dele: não vê seus arquivos do
cofre, não manda no sistema e não altera a base. Desinstalar apaga a caixa
inteira, com o vírus junto. Se algo estranho acontecer, dá para voltar ao
ponto limpo sem perder seus arquivos. Sendo sincero: impossível absoluto não existe e isso não é antivírus — é o vírus preso, sem comprometer o
sistema (D30/RF-74).

## Posso instalar algo direto no sistema? (porta do especialista, D38)

No uso comum, não — e isso protege você: a base é a casca lacrada e tudo roda isolado por cima. Só pessoa experiente, por caminho técnico deliberado, instala na base, e antes o sistema mostra mensagem clara com o risco e cancelar visível. Sem confirmação expressa, nada entra (D38/RF-77).

## E se faltar luz várias vezes? (ZFS resiliente, D39)

O sistema foi desenhado para acordar no último estado íntegro, sem tela de reparo e sem pergunta técnica. Pontos de volta ajudam a retornar ao estado limpo. Sendo sincero: trabalho que um programa ainda não salvou pode se perder e snapshot não substitui cópia de segurança externa se o disco quebrar. Mesmo com desligamentos bruscos repetidos, ele deve voltar ao último estado íntegro. O desempenho medido é publicado por entrega para essa proteção não deixar o sistema arrastado.

## A cara do sistema é só nossa? (ambiente gráfico único e original, D40)

Sim: por baixo fica o ambiente gráfico oficial, com suporte do fabricante; por cima, tema de janelas, ícones, fontes, cores, login, menu de programas e animações desenhados só para este projeto, do zero e super agradáveis. Nada é copiado de outro sistema. Antes de virar realidade, cada tela é mostrada e aprovada pelo criador, e o resultado é provado com captura real antes de publicar — bonito de verdade, não só no desenho (D40/RF-79).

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

## Atualizar sem senha e Debian já pronta (D42/RF-80)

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
