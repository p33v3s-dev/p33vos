# M1 · Camada de configuração

> **Referência dos módulos (M1–M8):** [M1 — Configuração](README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Loja](../m3-loja/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](../m6-perfil-kde/README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Wine invisível](../m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

Responsabilidade: ajustes declarativos sobre a base oficial, idempotentes. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/01-boot-e-login.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Inclui a política de contas do usuário comum (D19): elevação curta só da ação e `root` trancado; e a configuração da **sessão Wayland** (login SDDM sob KWin Wayland, D23/RF-68) — só configuração oficial por cima da base, sem tocar kernel/bootloader/base; circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Ajustes declarativos"] --> N1["Base oficial configurada<br/>sessão Wayland"]
    N1 --> N2["Contas e elevação curta"]
    N2 --> N3["Root trancado"]
```
