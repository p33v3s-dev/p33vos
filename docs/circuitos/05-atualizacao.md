# Circuito de atualização — M4, Atualizador (e M3, Programas, sem loja)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** tudo atualiza sozinho, sem senha nem clique, com ponto de volta guardado antes de qualquer troca.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Um clique, ponto de volta antes, volta atrás sozinho se não subir.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Atualizar tudo automaticamente, sem senha, sem clique e sem a pessoa precisar ver — pelo **pkgbase**, o método recomendado do fabricante na
15.2 (D23/RF-67): **base e programas juntos pelo mesmo gerenciador `pkg`**,
trocando a **base oficial** pela versão nova e reaplicando a nossa camada,
sem perder dados da pessoa e sem suporte eterno nosso à base. Mudanças
complexas próprias moram na camada/módulos separados; remendo só mínimo
isolado inevitável e inventariado (D24). `freebsd-update`
fica só como **caminho de transição registrado**, nunca o principal.
**Não há loja** (D-29): M3 é só a seleção de fábrica dos pacotes oficiais
— o mesmo `pkg` — e o resto entra por dois cliques da fonte oficial,
isolado (M7/M8); sem internet, explica sem erro técnico e o sistema
continua usável. Suporte da
base acompanhado em `versoes.md` (15.2 até 30/09/2027, série 15 até
31/12/2029).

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
    A["Atualização oficial percebida<br/>sozinha, sem senha nem clique"] --> B["Cria ponto de volta ZFS<br/>(ambiente de boot)"]
    B --> C["Atualiza base e programas<br/>pelo pkgbase (mesmo pkg)<br/>e reaplica a camada"]
    C --> T["Teste automático<br/>boot, circuitos e regressão"]
    T --> D{"Tudo verde, subiu<br/>e entrou?"}
    D -->|sim| E["Confirma e limpa o ponto antigo"]
    D -->|não| F["Volta atrás sozinho<br/>home oficial intacta"]
    F --> G["Avisa em linguagem simples<br/>e registra o motivo"]
```

## Passo a passo

1. O serviço do sistema percebe atualização oficial sozinho, em segundo plano; nenhum aviso exige ação, senha ou clique da pessoa comum.
2. **Conferência antes de mexer:** origem oficial e assinatura/hash, espaço
   livre para baixar e manter o ponto de volta, energia suficiente e
   inventário das peças nossas e de eventual instalação do especialista.
   Sem espaço ou sem origem verificada, adia com explicação simples; nunca
   apaga ponto de volta antigo para “caber” sem avisar.
3. **Antes** de atualizar, cria o **ponto de volta ZFS** (ambiente de
   boot/snapshot) — sem ele, não atualiza.
4. Base e programas atualizam juntos pelo **pkgbase** (mesmo `pkg`, módulo
   gráfico casando com o kernel); camada, módulos separados e remendos
   excepcionais ainda justificados são reaplicados de forma idempotente.
5. **Teste automático** de boot, circuitos e regressão roda na combinação
   nova; publicar/entregar só verde. Peça nossa incompatível é corrigida,
   desligada com aviso ou removida — nunca segura correção oficial.
6. Se subiu, entrou e o desktop respondeu na primeira entrada, confirma a
   versão nova. O ponto de volta anterior é mantido por janela curta e
   registrada de arrependimento; só depois é limpo, sem apagar cofre, caixas
   permanentes nem arquivos sincronizados depois da atualização.
7. Se não subiu, volta atrás sozinho com a home oficial intacta, avisa em
   linguagem simples e registra o motivo.

## Falhas e volta atrás

Volta atrás é requisito, não favor: atualização quebrada simulada tem de
restaurar o estado anterior. Nunca prometer atualização que nunca reinicia
ou nunca quebra (RI-21) — a promessa é o ponto de volta funcionando.
Teste antes de reiniciar prova pacotes, camada e circuitos que não exigem
boot; a prova de boot/login acontece na primeira entrada e só ela confirma a
troca. Queda de energia durante baixar/preparar mantém a versão atual;
durante a primeira entrada, o boot seguinte oferece a versão anterior.
Instalação feita pela porta do especialista não some em silêncio nem segura
correção oficial: ela é inventariada, reaplicada só se continuar compatível
e, se não for, desativada com aviso e registro. Atualização da base Debian
(M7) e do Wine (M8) tem ciclo próprio nos circuitos 06/08 e não é confundida
com a troca da casca FreeBSD.

## Contratos e o que nunca pode

- Nunca atualizar sem ponto de volta ZFS criado antes.
- Nunca tratar `freebsd-update` como caminho principal nem pkgbase como
  “ainda em evolução” (RI-27); transição, quando usada, é registrada.
- Nunca perder dados da pessoa ao trocar a base e reaplicar a camada.
- Nunca repositório paralelo inventado nem divergência silenciosa da base.
- Nunca publicar base nova sem teste automático verde (RF-70).
- Nunca segurar correção de segurança oficial por peça nossa incompatível.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-18, RF-19, RF-36…RF-40, RF-67, RF-69, RF-70, RF-80; UC-04, UC-05, UC-09; CU-09, CU-10, CU-16, CU-22 | atualizar em VM pelo pkgbase com ponto de volta ZFS; base nova + peças reaplicadas e teste automático verde/vermelho; falha forçada volta atrás sem perder home; offline explica sem travar |

## Estados da atualização

```mermaid
stateDiagram-v2
    [*] --> Atual: sistema funcionando
    Atual --> PontoDeVolta: serviço percebe atualização oficial
    PontoDeVolta --> Atualizando: base nova pelo pkgbase + peças
    Atualizando --> Testando: teste automático
    Testando --> Atual: verde, subiu e conferiu
    Testando --> VoltouAtras: vermelho ou não subiu
    Atualizando --> VoltouAtras: não subiu ou quebrou
    VoltouAtras --> Atual: estado anterior restaurado
```
> D24: remendo mínimo isolado só quando inevitável; teste automático a cada base nova.

Defesa em camadas (D30/RF-74): ponto de volta limpo e atualização oficial rápida são camadas da defesa contra vírus; correção oficial nunca espera peça nossa.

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

## Atualização automática total, sem senha (D42/RF-80)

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
