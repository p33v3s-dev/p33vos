# M2 · Instalador

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** as telas guiadas que instalam o sistema e criam a conta única comum.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: telas guiadas que instalam a base oficial **por pkgbase** (sistema base empacotado, método recomendado do fabricante na 15.2 — D23/RF-67; ZFS/ambientes de boot por padrão) e depois a camada. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/02-instalador.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Cria a conta única comum do usuário (D19), com `root` trancado; circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Telas guiadas"] --> N1["Motor oficial instala<br/>base por pkgbase"]
    N1 --> N2["Conta única criada"]
    N2 --> N3["Camada aplicada<br/>login Wayland"]
```

Instalador entrega a abertura do bootloader amigável configurada e declara o limite do firmware (D25).

ZFS resiliente (D39/RF-78): este módulo respeita a fundação íntegra — integridade conferida, último estado íntegro após desligamento brusco, ponto de volta antes de risco, verificação em hora ociosa e desempenho medido/publicado por entrega.

## Debian pronta de fábrica (D42/RF-80)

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
