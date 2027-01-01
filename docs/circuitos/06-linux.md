# Circuito Linux — VM invisível, .deb com dois cliques — M7, Linux invisível

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** programa Linux Debian instala com dois cliques, isolado, sem você ver a máquina virtual por trás.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisões D16/D18 no `AGENTS.md`,
> D-15/D-17 na etapa 1). Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-25…RF-28, RF-48…RF-52, RF-58 e RNF-15/RNF-16 na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Programa Linux roda sem a pessoa configurar nada e sem depender só do
Linuxulator: uma **máquina virtual invisível** guarda **uma base compartilhada** — **só com Debian, para `.deb`** (D28), sem mexer no kernel no começo — dormindo até
ser chamada. **Cada aplicação vive em contêiner isolado** dentro dela.
outros formatos de pacote estão **fora do desenho inicial**, sem promessa: pacote de outro formato
recebe explicação simples, nunca instalação fingida. Para quem não sabe informática: dois cliques no pacote, o sistema
resolve tudo por trás. Para usuário avançado: terminais específicos atrás de
confirmação. Kernel, bootloader e base são oficiais do fabricante, nunca fork divergente (D24). A
janela do programa aparece na **sessão Wayland** do M6 — Perfil KDE
(D23/RF-68); como ela é apresentada (inclusive programa Linux que espera
X11) é item provado na **lista honesta**, nunca promessa genérica.

**Estratégia de leveza (D18/D28):** a base é **mínima** — só o essencial
para rodar programa, sem área de trabalho nem programas repetidos dela — e
**já vem junto na mídia/instalação, pronta de fábrica** (D42): o primeiro `.deb` não espera baixar a base; o incremento inicial é enxuto (cerca de 220–330 MiB de referência, D45) e medido por entrega. A base é **compartilhada** por todos
os contêineres — dez programas não são dez sistemas, cada
aplicação guarda só o que é dela. Fechou o último programa Linux, a
base **dorme e libera a memória**. O armazenamento usa **compressão e
deduplicação** (o que é igual guarda uma vez só), há **limpeza automática**
de cache e temporários, e **desinstalar devolve o espaço inteiro**.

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
    A["Dois cliques num .deb<br/>da fonte oficial (sem loja)"] --> A2["Janela simples: nome e desenho<br/>do programa + botão Instalar"]
    A2 --> C["Acorda a base Debian<br/>na VM invisível (só Debian, D28)"]
    C --> E["Cria contêiner isolado<br/>da aplicação"]
    E --> F["Instala dependências dentro<br/>do contêiner (ambiente de execução etc.)"]
    F --> G["Pronto! + botão Abrir agora<br/>ícone criado, abre como comum"]
    G --> H["Desinstalar = remover<br/>o contêiner"]
    H --> I{"Guardar arquivos<br/>salvos?"}
    I -->|sim| J["Sincroniza aprovados<br/>para a home oficial"]
    I -->|não| K["Apaga tudo junto"]
```

## Passo a passo (pessoa leiga)

1. Dois cliques no `.deb` baixado. Abre uma **janelinha simples**
   com o **nome e o desenho do programa** e um **botão grande: Instalar**.
   Nenhuma pergunta técnica.
2. A pessoa clica em **Instalar** e vê uma barrinha com **frases de gente**
   — “preparando”, “instalando”, “quase lá”. Por trás, o sistema reconhece
   o pacote e acorda a base Debian. A base Debian já veio instalada pronta de fábrica (D42); no primeiro `.deb`, ela só acorda, sem baixar a base. A VM nunca aparece como VM.
3. Cria o contêiner isolado da aplicação e instala dentro dele tudo que ela
   pedir — ambiente de execução, bibliotecas, o que for — sem sujar o resto do sistema.
   A base Debian compartilhada é **somente leitura** para as aplicações: o
   que um `.deb` escreve, inclusive scripts de instalação, fica na camada
   gravável do contêiner dele e não altera a base nem o vizinho. Arquitetura
   incompatível, dependência sem origem confiável ou pedido de acesso fora
   da caixa barra antes, em linguagem simples.
4. No fim: **Pronto!**, com botão **Abrir agora**; o ícone já está na área de
   trabalho/menu e o programa abre como qualquer outro. **Não há loja**
   (D-29): o `.deb` vem da fonte oficial do programa; descobrir programa
   é fora do sistema, instalar é dois cliques.
   **Nenhuma palavra técnica** aparece em nenhuma tela — nada de
   dependência, repositório, contêiner ou VM (RF-58/RNF-16).
5. A aplicação não enxerga outras aplicações nem a home oficial; arquivo só
   atravessa pela sincronização aprovada (circuito 04).
6. **Desinstalar é remover o contêiner**: programa, dependências e sujeira
   somem juntos e o espaço **daquele contêiner** volta; a base Debian
   compartilhada só é removida quando nenhum programa Linux restar e a pessoa
   confirmar liberar esse espaço. Antes, pergunta simples: guardar os
   arquivos salvos ou apagar tudo?
   Instalar de novo ou atualizar pelo novo `.deb` reconhece o mesmo programa:
   mostra que é atualização/reinstalação, preserva arquivos e caixa conforme
   a escolha da pessoa e nunca cria dois ícones divergentes do mesmo dono.
7. Último programa Linux fechado: a base **dorme e libera a memória**.

## Usuário avançado: terminais específicos

Atrás de confirmação explícita, nunca por acidente:

- **Terminal do sistema** — FreeBSD oficial, para suporte e curiosidade,
  sem virar atalho para instalar na casca: escrita na base continua só pela
  porta do especialista (circuito 09).
- **Terminal Debian** — dentro da base dos `.deb`.
- **Terminal da aplicação** — dentro do contêiner de um programa, para
  investigar problema dele sem tocar no resto.

Proteções: terminal de contêiner/base **não alcança a home oficial**; existe
**ponto de volta** do contêiner para desfazer mexida de suporte sem
reinstalar nada.

Rede e dispositivos seguem a mesma regra das portas do circuito 03:
fechados por padrão até decisão própria; quando uma porta for aprovada, ela
vale só para aquele contêiner, sem alcançar home oficial, outros contêineres
nem serviços locais do hospedeiro por conveniência. Programa que precise de
serviço sempre ligado não mantém a VM acordada escondido: ou entra na lista
honesta com esse custo visível, ou dorme junto com o último programa.

## Falhas e volta atrás

- Pacote quebrado ou necessidade impossível: explicação **em linguagem
  simples antes** de bagunçar, dizendo o que fazer, **sem código de erro**;
  nada fica instalado pela metade.
- Instalação interrompida: contêiner incompleto é removido ou restaurado do
  ponto de volta; o sistema continua usável.
- Limites honestos, mitigados pela leveza (D18/D28): disco só da base mínima
  Debian, memória só da base acordada; primeiro `.deb` não espera baixar a base (já instalada), com incremento inicial enxuto de cerca de 220–330 MiB de referência (D45), medido por entrega; GPU pesada/jogo e hardware especial
  sofrem. Medições de disco/memória por release (RNF-15).
  **Lista honesta** (funciona / ressalva / não funciona / não testado, com
  versão e data) continua obrigatória; nunca prometer "todo pacote do mundo".

## Contratos e o que nunca pode

- Nunca exigir terminal, loja ou conhecimento de informática da pessoa comum.
- Nunca mostrar jargão (dependência, repositório, contêiner, VM) nem código
  de erro ao usuário super leigo; detalhe técnico só na porta avançada.
- Nunca encher a ISO/disco com base completa ou duplicada por aplicação — a Debian que vem junto é mínima, única e compartilhada (D42) —,
  nem manter base acordada sem programa aberto (RNF-15/RI-24).
- Nunca instalar dependência fora do contêiner da aplicação.
- Nunca furar o cofre: contêiner e terminais não alcançam a home oficial.
- Nunca mexer em kernel/bootloader/base para "fazer caber" um pacote.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-25…RF-28, RF-46, RF-48…RF-52, RF-58, RF-80, RNF-15, RNF-16; UC-06, CU-22 | `.deb` de teste com dependência instalam pelo fluxo Instalar → frases de gente → Pronto!/Abrir agora, zero jargão, ícone criado; ISO com a base Debian pronta de fábrica (maior, medido), base mínima compartilhada e primeiro `.deb` sem baixar a base, dormindo sem gastar memória, desinstalar devolve o espaço (medições registradas); contêiner não vê home oficial nem vizinho; terminais pedem confirmação e ponto de volta restaura; lista honesta confere com testes |

## Sequência dos dois cliques

```mermaid
sequenceDiagram
    actor U as Pessoa leiga
    participant S as P33VOS
    participant B as Base Debian
    participant C as Contêiner da aplicação
    U->>S: dois cliques no pacote
    S-->>U: nome, desenho e botão Instalar
    U->>S: Instalar
    S->>B: acorda a base Debian já instalada
    B->>C: cria contêiner e instala dependências dentro
    S-->>U: Pronto! Abrir agora, ícone criado
```

## Ciclo de vida seguro da base Debian (D26/D28/RF-72)

A VM invisível não nasce de qualquer imagem e nunca envelhece esquecida:

1. **ISO/base correta:** só Debian, para `.deb` (D28),
   versão fixada em `versoes.md`, baixada só da **origem oficial** e aceita
   somente com **assinatura/hash verificados**. Origem duvidosa não entra.
2. **Inventário vivo:** a base registra versão, data, fim de suporte,
   correções pendentes e contêineres que dependem dela.
3. **Monitoramento:** o sistema identifica **nova versão do Linux**,
   correção de segurança comum e **correção crítica**/fim de suporte.
4. **Decisão registrada:** atualizar no lugar quando seguro; **refazer a
   VM/base** quando a versão sair de suporte, a correção crítica exigir
   reconstrução ou a base estiver velha demais para confiar.
5. **Reconstrução segura:** ponto de volta antes, base nova verificada,
   contêineres **preservados ou migrados** com arquivos aprovados, teste de
   abertura dos programas e só então troca. Falhou: volta atrás.
6. **Aviso simples:** “Atualizamos a base dos programas Linux para manter
   você seguro” — sem jargão, sem pedir decisão técnica à pessoa leiga.
7. **Nunca esquecida:** base sem suporte, vulnerável conhecida ou sem origem
   verificada bloqueia instalação nova e gera ação/aviso até resolver.

```mermaid
flowchart TB
    O["Origem oficial Debian<br/>assinatura/hash verificados"] --> B["VM/base correta<br/>versão inventariada"]
    B --> M{"Monitora versão<br/>e correções"}
    M -->|"correção comum"| U["Atualiza no lugar<br/>com ponto de volta"]
    M -->|"nova versão, crítica<br/>ou fim de suporte"| R["Refaz VM/base<br/>origem verificada"]
    U --> T["Testa contêineres"]
    R --> P["Preserva/migra contêineres<br/>e arquivos aprovados"] --> T
    T -->|"verde"| A["Troca e avisa<br/>em frase simples"]
    T -->|"vermelho"| V["Volta atrás<br/>nunca troca quebrado"]
    B --> X["Velha/vulnerável/sem origem<br/>bloqueia e avisa"]
```

Rastreabilidade D26: RF-48…RF-52, RF-72, RI-30, ADR-014, R-15; prova com
simulação de nova versão/correção crítica, migração e volta atrás.

> D26: origem oficial verificada; nunca VM velha vulnerável esquecida.

Defesa em camadas (D30/RF-74): `.deb` malicioso fica no contêiner Debian dele, sem cofre/admin/base; desinstalar remove contêiner e vírus junto.

## Debian já instalada e atualização automática (D42/RF-80)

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
