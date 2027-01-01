# Fluxograma completo do P33VOS — o sistema inteiro em um desenho

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** ligou, entrou, clicou duas vezes e abriu — e cada programa roda na sua caixa, sem tocar no cofre nem na base.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

![Fluxograma completo do P33VOS](../../assets/conceito/fluxograma-completo-v1.png)

Pedido do criador em 2026-12-31: **todo o circuito de forma lógica e
compreensível, como um fluxograma**. Este documento junta os circuitos
[00–09](README.md) em um único fluxo, do ligar o computador até guardar
(ou não) um arquivo no cofre. Cada caixa do desenho aponta para o
circuito detalhado correspondente.

## O fluxograma

```mermaid
flowchart TB
    LIGA["1 · Ligou o computador<br/>bootloader amigável (M1 — Configuração): logo, sem log na tela<br/>Esc mostra detalhes e recuperação"]
    LIGA --> INSTALADO{"Já está instalado?"}
    INSTALADO -->|"não"| INSTALADOR["2 · Instalador (M2 — Instalador)<br/>confere disco e hardware · aviso claro antes de apagar<br/>base oficial por pkgbase · conta comum · ZFS ativo<br/>VM Debian enxuta já vem junto<br/>base mínima sem desktop, cerca de 220–330 MiB"]
    INSTALADO -->|"sim"| LOGIN["3 · Login (M6 — Perfil KDE)<br/>tela de login nossa, sessão Wayland<br/>conta comum no dia a dia · root trancado"]
    INSTALADOR --> LOGIN
    LOGIN --> SENHA{"Senha certa?"}
    SENHA -->|"não"| LOGIN
    SENHA -->|"sim"| DESKTOP["4 · Área de trabalho (M6 — Perfil KDE)<br/>desktop limpo e original<br/>elevação com senha só no momento certo"]
    DESKTOP --> QUER{"O que a pessoa quer fazer?"}
    QUER --> FABRICA["Programa de fábrica (M3 — Programas)<br/>poucos programas oficiais, sem loja<br/>dois cliques e abre"]
    QUER --> DEB[".deb da fonte oficial (M7 — Linux invisível)<br/>Debian invisível enxuto, contêiner isolado<br/>base compartilhada somente leitura<br/>dependência sob demanda"]
    QUER --> EXE[".exe/.msi da fonte oficial (M8 — Compatibilidade isolada)<br/>Wayland direto por padrão<br/>Xwayland automático só se o programa exigir"]
    AUTO["Atualização automática total (M4 — Atualizador + M7 — Linux invisível)<br/>sem senha nem clique · base FreeBSD, programas oficiais e VM Debian<br/>ciclos separados · ponto de volta · falha volta sozinha"]
    DESKTOP -.->|"em segundo plano"| AUTO
    FABRICA --> GUARDIAO["5 · Guardião (M5 — Guardião) — caixa isolada<br/>cada programa nasce isolado, cópia da estrutura<br/>da home sem o sensível · sem home oficial<br/>sem admin · sem tocar a base"]
    DEB --> GUARDIAO
    EXE --> GUARDIAO
    GUARDIAO --> COFRE{"Guardar no cofre?"}
    COFRE -->|"sim, aprova"| SINCRONIZA["Sincronização aprovada item a item,<br/>com histórico — só atravessa<br/>o que a pessoa aprovar"]
    COFRE -->|"não aprova"| DESTROI["Caixa temporária é destruída<br/>nada entra no cofre sem aprovação"]
    AUTO --> PONTO["Ponto de volta ZFS<br/>antes de atualizar, ponto de volta limpo<br/>base nova + peças, teste automático"]
    PONTO --> SUBIU{"Subiu bem?"}
    SUBIU -->|"sim"| PRONTO["Pronto — sistema atualizado<br/>correção de segurança nunca fica presa"]
    SUBIU -->|"não"| VOLTA["Volta atrás sozinho<br/>para o ponto de volta limpo"]
    VOLTA --> DESKTOP
    PRONTO --> DESKTOP
    BASE["Base = casca lacrada · ZFS resiliente · porta do especialista<br/>usuário comum não instala nada na base FreeBSD oficial<br/>especialista só por caminho técnico deliberado, com mensagem<br/>clara, cancelar visível e confirmação expressa<br/>ZFS confere integridade, sobrevive a desligamentos bruscos<br/>repetidos e mantém desempenho medido"]
    GUARDIAO -.->|"nunca toca"| BASE
    AUTO -.->|"troca a casca pela oficial nova"| BASE
```

## Passo a passo, em linguagem simples

| Passo | O que acontece | Quem faz | Circuito detalhado |
|---|---|---|---|
| 1. Ligou | Logo na tela, sem log; Esc mostra detalhes e recuperação | M1 — Configuração | [01 boot e login](01-boot-e-login.md) |
| 2. Instalar (só na primeira vez) | Confere disco/hardware, avisa antes de apagar, instala base oficial por pkgbase e VM Debian enxuta pronta de fábrica (base mínima sem desktop, cerca de 220–330 MiB de referência), cria conta comum, ZFS ativo | M2 — Instalador | [02 instalador](02-instalador.md) |
| 3. Login | Tela nossa em Wayland; conta comum; root trancado | M6 — Perfil KDE | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| 4. Área de trabalho | Desktop limpo e original; senha só no momento certo | M6 — Perfil KDE | [09 contas](09-contas-e-seguranca.md) |
| 5a. Programa de fábrica | Poucos programas oficiais, sem loja; dois cliques e abre | M3 — Programas | [05 atualização](05-atualizacao.md) |
| 5b. Programa .deb | Debian invisível enxuto em contêiner isolado, base compartilhada somente leitura e dependência sob demanda, sem palavra técnica | M7 — Linux invisível | [06 Linux](06-linux.md) |
| 5c. Programa .exe/.msi | Compatibilidade isolada, Wayland direto, Xwayland automático se exigir | M8 — Compatibilidade isolada | [08 compatibilidade](08-compatibilidade.md) |
| 6. Caixa isolada | Todo programa nasce isolado pelo Guardião, cópia sem o sensível | M5 — Guardião | [03 home isolada](03-home-isolada-guardiao.md) |
| 7. Guardar no cofre? | Só sincroniza o que a pessoa aprovar; o resto é destruído | M5 — Guardião | [04 sincronização](04-sincronizacao.md) |
| 8. Atualizar sozinho | Sem senha nem clique: base FreeBSD, programas oficiais e VM Debian em ciclos separados; ponto de volta ZFS, teste e volta atrás sozinha | M4 — Atualizador · M7 — Linux invisível | [05 atualização](05-atualizacao.md) |
| Sempre | Base é casca lacrada; especialista só pela porta técnica com aviso; ZFS íntegro sem matar desempenho | M1 — Configuração | [07 contratos](07-contratos-e-fronteiras.md) · [09 contas](09-contas-e-seguranca.md) |

## As três regras que o desenho inteiro obedece

1. **Nada toca o cofre sem aprovação:** a única porta da home oficial é o
   M5 — Guardião, com sincronização aprovada item a item e histórico.
2. **Nada toca a base no uso comum:** a base FreeBSD oficial é a casca
   lacrada; programa de fora nasce isolado e, ao desinstalar, leva a
   caixa junto. Especialista só pela porta técnica deliberada, com
   mensagem clara, cancelar visível e confirmação expressa.
3. **Tudo tem volta:** ponto de volta ZFS antes de atualizar e de mudança
   arriscada; desligamento brusco repetido acorda no último estado
   íntegro; atualização que não sobe volta atrás sozinha.

Nada implementado ainda — **projeto conceitual atual aprovado em
2027-01-01 (D48), só o conceitual; criação ainda não**. Etapas 5–7 e
criação continuam esperando um “pode” separado do criador.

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

## Ícone discreto de atualização no fluxograma (D43/RF-81)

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
