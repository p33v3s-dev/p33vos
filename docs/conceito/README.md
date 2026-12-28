# docs/conceito — conceito em detalhe

`home-isolada.md`: o desenho completo da home isolada (ciclo de vida, cópia sem o sensível, ameaças, requisitos e testes). Resumo na etapa 4.

```mermaid
flowchart LR
    N0["Home oficial, cofre"] --> N1["Guardião"]
    N1 --> N2["Caixa de cada programa"]
    N2 --> N3["Sincronização aprovada"]
```
