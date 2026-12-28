# M8 · Windows por Wine invisível

Responsabilidade: Wine escondido na camada, configurado de fábrica; dois cliques em `.exe`/`.msi` instala isolado no contêiner da aplicação e cria ícone, sem nenhuma tela ou erro do Wine para a pessoa comum; mensagem simples se não funcionar; lista honesta; VM Windows invisível só com licença do usuário, nunca distribuir Windows/Microsoft; terminal avançado atrás de confirmação com ponto de volta. Contrato na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md), circuito em [08-windows.md](../../docs/circuitos/08-windows.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Dois cliques no instalador"] --> N1["Lista honesta"]
    N1 --> N2["Wine invisível"]
    N2 --> N3["Contêiner isolado e ícone"]
```
