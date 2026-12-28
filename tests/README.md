# tests — testes

Pirâmide: unitários, integração e ponta a ponta (boot no QEMU). Cada requisito com teste correspondente; rastreabilidade requisito→teste.

```mermaid
flowchart TB
    U["Unitários<br/>peças nossas"] --> I["Integração<br/>módulos conversando"]
    I --> E["Ponta a ponta na ISO<br/>como o usuário vive"]
    E --> C["Teste do criador<br/>painel e pode publicar"]
```
