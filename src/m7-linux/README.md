# M7 · Linux por VM invisível

Responsabilidade: VM Linux invisível leve — bases Debian (`.deb`) e Rocky (`.rpm`) mínimas, baixadas só no primeiro uso de cada família, compartilhadas e dormindo liberando memória, compressão/deduplicação e limpeza automática; contêiner isolado por aplicação; fluxo super leigo nome/desenho/botão Instalar → frases de gente → Pronto!/Abrir agora e ícone, zero jargão (loja opcional); desinstalar remove o contêiner devolvendo o espaço e perguntando guardar arquivos; terminais avançados atrás de confirmação com ponto de volta; lista honesta. Contrato na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md), circuito em [06-linux.md](../../docs/circuitos/06-linux.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Dois cliques no pacote"] --> N1["Base Debian ou Rocky"]
    N1 --> N2["Contêiner isolado"]
    N2 --> N3["Pronto, abrir agora"]
```
