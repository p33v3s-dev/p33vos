# M8 · Programas .exe/.msi por compatibilidade isolada

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** programa .exe/.msi com dois cliques, isolado, sem ver o Wine.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: Wine escondido na camada, configurado de fábrica, com a janela em **Wayland direto por padrão** na sessão Wayland do M6, com Xwayland automático só se o programa exigir e **teste próprio na lista honesta** (compartilhamento de tela, GPU e captura — D23/RF-68); dois cliques em `.exe`/`.msi` instala isolado no contêiner da aplicação e cria ícone, sem nenhuma tela ou erro do Wine para a pessoa comum; mensagem simples se não funcionar; lista honesta; VM de sistema proprietário de terceiro só com licença do usuário, nunca distribuir sistema proprietário de terceiro nem material do fabricante dele; terminal avançado atrás de confirmação com ponto de volta. Contrato na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md), circuito em [08-compatibilidade.md](../../docs/circuitos/08-compatibilidade.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Dois cliques no instalador"] --> N1["Lista honesta"]
    N1 --> N2["compatibilidade isolada"]
    N2 --> N3["Contêiner isolado e ícone<br/>Wayland direto por padrão"]
```

compatibilidade isolada é camada nossa; não exige fork divergente do kernel/base (D24).

Defesa em camadas contra vírus (D30/RF-74): este módulo cumpre sua camada — isolamento/base lacrada/menor poder/ponto de volta/atualização rápida conforme o circuito — sem prometer impossível absoluto nem antivírus.
