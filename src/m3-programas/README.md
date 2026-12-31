# M3 · Programas

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** os poucos programas de fábrica, escolhidos a dedo — sem loja para manter.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: **sem loja de instalação** (D31) — sem catálogo, servidor nem curadoria nossos para manter. O M3 é só a **seleção enxuta e versionada** dos poucos programas de fábrica, um de cada, vindos dos **pacotes oficiais** (`pkg`, o mesmo gerenciador que por **pkgbase** instala e atualiza a própria base — D23) e atualizados junto dela pelo M4 — Atualizador. O resto a pessoa baixa da **fonte oficial** do programa e instala por **dois cliques** (`.deb` no M7 — Linux invisível, `.exe`/`.msi` no M8 — Compatibilidade isolada), sempre isolado pelo M5 — Guardião. Contrato na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md), circuito em [05-atualizacao.md](../../docs/circuitos/05-atualizacao.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Programas<br/>pacotes oficiais"] --> N1["Atualizam com a base<br/>pelo M4 (pkgbase)"]
    N2["Arquivo da fonte oficial<br/>.deb / .exe"] --> N3["Dois cliques, isolado<br/>M7 / M8 + Guardião"]
```

Sem loja nunca segura correção oficial nem instala peça que vire fork silencioso (D24).

## Programas oficiais atualizam sozinhos (D42/RF-80)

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
