# Versionamento e releases

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** cada versão é numerada, testável e com caminho de volta para a anterior.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Versionamento semântico, changelog Keep a Changelog, tag e release só com artefato testável — e rollback sempre conhecido antes de publicar.

- **Número:** `MAIOR.MENOR.CORREÇÃO`; especificação sem sistema publicado não finge release de sistema.
- **Release:** ISO bootável sem compactar como asset da release com tag, SHA256 e guia de teste; nunca ISO dentro do repositório nem pasta de releases.
- **Antes de publicar:** conferidor verde, ISO provada em VM, captura real, lista honesta e medições atualizadas, aprovação do criador sobre o artefato testado.
- **Rollback:** ponto de volta ZFS no sistema da pessoa e, no projeto, voltar à última tag boa; nunca reescrever histórico publicado.
- **Base nova:** trocar a base oficial fixada em `versoes.md` **pelo pkgbase** (caminho principal; `freebsd-update` só transição), reconferir método recomendado, sessão gráfica e datas de suporte nas fontes oficiais (RNF-19), reaplicar camada/módulos/remendos ainda justificados, inventariar divergências e repetir teste automático + pirâmide inteira; publicar só verde (D24/RF-70).

```mermaid
flowchart LR
    D["Desenvolver em branch curta"] --> T["Testes verdes"]
    T --> I["ISO + SHA256 + guia"]
    I --> A{"Criador aprovou<br/>o artefato testado?"}
    A -->|"sim"| R["Tag + release"]
    A -->|"não"| D
    R -->|"quebrou"| B["Rollback: última tag boa"]
```

