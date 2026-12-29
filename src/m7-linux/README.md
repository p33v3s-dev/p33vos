# M7 · Linux por VM invisível

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** programa Linux Debian com dois cliques, isolado, sem ver a máquina virtual.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: VM Linux invisível leve — base Debian (`.deb`) mínima, baixada só no primeiro uso, compartilhada e dormindo liberando memória, compressão/deduplicação e limpeza automática; contêiner isolado por aplicação; fluxo super leigo nome/desenho/botão Instalar → frases de gente → Pronto!/Abrir agora e ícone, zero jargão (sem loja); desinstalar remove o contêiner devolvendo o espaço e perguntando guardar arquivos; terminais avançados atrás de confirmação com ponto de volta; lista honesta (incluindo como a janela aparece na **sessão Wayland** do M6, D23/RF-68). Contrato na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md), circuito em [06-linux.md](../../docs/circuitos/06-linux.md). Estado: especificado; implementação por entrega da etapa 7.

```mermaid
flowchart LR
    N0["Dois cliques no pacote"] --> N1["Base Debian"]
    N1 --> N2["Contêiner isolado"]
    N2 --> N3["Pronto, abrir agora"]
```

VM Linux é camada nossa; não exige fork divergente do kernel/base (D24).

**Ciclo de vida D26:** ISO/base correta Debian de origem oficial verificada, inventário de versão/suporte, monitoramento de nova versão/correção crítica, reconstrução com ponto de volta, contêineres preservados/migrados, teste antes da troca e aviso simples. Nunca VM velha vulnerável esquecida.

Defesa em camadas contra vírus (D30/RF-74): este módulo cumpre sua camada — isolamento/base lacrada/menor poder/ponto de volta/atualização rápida conforme o circuito — sem prometer impossível absoluto nem antivírus.
