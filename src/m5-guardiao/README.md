# M5 · Guardião da home isolada

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** o Guardião cria a caixa de cada programa e é a única porta do cofre.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: criar, isolar, sincronizar e aposentar homes isoladas. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/03-home-isolada-guardiao.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Home oficial, cofre"] --> N1["Guardião"]
    N1 --> N2["Caixa sem o sensível"]
    N2 --> N3["Sincronização aprovada"]
```

Guardião usa mecanismos oficiais primeiro; mudança complexa segue os degraus D24.

Defesa em camadas contra vírus (D30/RF-74): este módulo cumpre sua camada — isolamento/base lacrada/menor poder/ponto de volta/atualização rápida conforme o circuito — sem prometer impossível absoluto nem antivírus.

Porta do especialista (D38/RF-77): este módulo cumpre sua parte da casca lacrada — usuário comum não instala na base, tudo isolado por cima; pessoa experiente só por caminho técnico deliberado, com mensagem clara, cancelar visível, confirmação expressa, registro e ponto de volta. Sem confirmação expressa, nada entra.

ZFS resiliente (D39/RF-78): este módulo respeita a fundação íntegra — integridade conferida, último estado íntegro após desligamento brusco, ponto de volta antes de risco, verificação em hora ociosa e desempenho medido/publicado por entrega.
