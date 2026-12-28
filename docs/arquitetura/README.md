# docs/arquitetura — arquitetura

A visão de circuitos ganhou **parte dedicada** em
[`docs/circuitos/`](../circuitos/README.md) (um documento por circuito:
geral, boot/login, instalador, home isolada/Guardião, sincronização,
atualização, Linux, contratos/fronteiras, Windows e contas/segurança). `circuitos-logicos.md` fica
como apontamento para o caminho antigo. A etapa 5 é o documento-mãe.

```mermaid
flowchart LR
    N0["Etapa 5, documento-mãe"] --> N1["Circuitos dedicados"]
    N1 --> N2["Um documento por circuito"]
    N2 --> N3["Diagrama e rastreabilidade"]
```
