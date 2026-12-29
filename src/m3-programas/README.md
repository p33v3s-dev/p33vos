# M3 · Programas de fábrica

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** os poucos programas de fábrica, escolhidos a dedo — sem loja para manter.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: **sem loja de instalação** (D31) — sem catálogo, servidor nem curadoria nossos para manter. O M3 é só a **seleção enxuta e versionada** dos poucos programas de fábrica, um de cada, vindos dos **pacotes oficiais** (`pkg`, o mesmo gerenciador que por **pkgbase** instala e atualiza a própria base — D23) e atualizados junto dela pelo M4 — Atualizador. O resto a pessoa baixa da **fonte oficial** do programa e instala por **dois cliques** (`.deb` no M7 — Linux invisível, `.exe`/`.msi` no M8 — Compatibilidade isolada), sempre isolado pelo M5 — Guardião. Contrato na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md), circuito em [05-atualizacao.md](../../docs/circuitos/05-atualizacao.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Programas de fábrica<br/>pacotes oficiais"] --> N1["Atualizam com a base<br/>pelo M4 (pkgbase)"]
    N2["Arquivo da fonte oficial<br/>.deb / .exe"] --> N3["Dois cliques, isolado<br/>M7 / M8 + Guardião"]
```

Sem loja nunca segura correção oficial nem instala peça que vire fork silencioso (D24).
