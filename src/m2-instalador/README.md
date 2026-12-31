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

**Atualização automática total e Debian já na instalação (D42/RF-80):** tudo atualiza **sozinho, sem senha, sem forçar e sem a pessoa precisar ver ou clicar** — **base FreeBSD oficial**, **programas oficiais instalados** e **VM Debian** — em **ciclos separados**, só de origem oficial verificada, com **ponto de volta** antes, teste e **falha voltando sozinha** com aviso simples depois. Quem executa é serviço do sistema com poder estreito e registrado, nunca programa de fora nem elevação aberta; reinício nunca é forçado no meio do trabalho — quando a troca exigir boot, ela é preparada e confirmada na próxima entrada natural. A **VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica**, para o primeiro `.deb` não esperar baixar; ISO/disco maiores são o limite honesto, medido por entrega. Se a Debian instalada estiver atrás de correção crítica, ela atualiza automaticamente em segundo plano e uso novo inseguro é barrado com frase simples até ficar segura.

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
