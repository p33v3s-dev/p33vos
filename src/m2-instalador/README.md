# M2 · Instalador gráfico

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
