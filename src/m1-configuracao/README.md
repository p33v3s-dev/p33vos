# M1 · Camada de configuração

> **Referência dos módulos (M1–M8):** [M1 — Configuração](README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** os ajustes prontos sobre a base oficial: boot silencioso, contas e elevação curta.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: ajustes declarativos sobre a base oficial, idempotentes. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/01-boot-e-login.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Inclui a política de contas do usuário comum (D19): elevação curta só da ação e `root` trancado; e a configuração da **sessão Wayland** (login SDDM sob KWin Wayland, D23/RF-68) — só configuração oficial por cima da base, sem tocar kernel/bootloader/base; circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Ajustes declarativos"] --> N1["Base oficial configurada<br/>sessão Wayland"]
    N1 --> N2["Contas e elevação curta"]
    N2 --> N3["Root trancado"]
```

**Fork suave (sistema derivado) (D24):** o M1 guarda a fronteira declarativa da camada e o inventário do que é configuração, módulo separado ou remendo mínimo excepcional. Mudança complexa sobe os degraus camada → módulo separado nas portas oficiais → contribuição ao fabricante → remendo mínimo isolado inevitável, sempre com dono, teste, revisão e plano de saída. Detalhe em [`docs/arquitetura/modelo-sistema-proprio.md`](../../docs/arquitetura/modelo-sistema-proprio.md).

**Bootloader amigável (D25):** o M1 guarda configuração/tema oficiais da abertura, Esc/menu simples e recuperação visível; peça separada só se configuração não bastar, testada a cada base.

Defesa em camadas contra vírus (D30/RF-74): este módulo cumpre sua camada — isolamento/base lacrada/menor poder/ponto de volta/atualização rápida conforme o circuito — sem prometer impossível absoluto nem antivírus.

Porta do especialista (D38/RF-77): este módulo cumpre sua parte da casca lacrada — usuário comum não instala na base, tudo isolado por cima; pessoa experiente só por caminho técnico deliberado, com mensagem clara, cancelar visível, confirmação expressa, registro e ponto de volta. Sem confirmação expressa, nada entra.

ZFS resiliente (D39/RF-78): este módulo respeita a fundação íntegra — integridade conferida, último estado íntegro após desligamento brusco, ponto de volta antes de risco, verificação em hora ociosa e desempenho medido/publicado por entrega.
