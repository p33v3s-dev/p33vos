# M4 · Atualizador

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** atualizar com um clique, com ponto de volta e volta atrás se algo der errado.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: atualizar com um clique pelo **pkgbase** (base e programas juntos pelo mesmo `pkg`, método recomendado do fabricante — D23/RF-67; `freebsd-update` só transição registrada), com **ponto de volta ZFS criado antes** e volta atrás. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/05-atualizacao.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Aviso simples"] --> N1["Ponto de volta ZFS"]
    N1 --> N2["Base e programas pelo pkgbase<br/>camada reaplicada"]
    N2 --> N3["Voltar atrás se quebrar"]
```

**Atualização oficial do fork suave (D24):** a cada base/correção oficial, o M4 entrega a combinação base nova + camada + módulos separados + remendos ainda justificados somente depois do teste automático verde e do ponto de volta ZFS. Peça incompatível nunca segura correção de segurança. Detalhe em [`docs/arquitetura/modelo-sistema-proprio.md`](../../docs/arquitetura/modelo-sistema-proprio.md) e no [circuito 05](../../docs/circuitos/05-atualizacao.md).

Defesa em camadas contra vírus (D30/RF-74): este módulo cumpre sua camada — isolamento/base lacrada/menor poder/ponto de volta/atualização rápida conforme o circuito — sem prometer impossível absoluto nem antivírus.

ZFS resiliente (D39/RF-78): este módulo respeita a fundação íntegra — integridade conferida, último estado íntegro após desligamento brusco, ponto de volta antes de risco, verificação em hora ociosa e desempenho medido/publicado por entrega.
