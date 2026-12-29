# M6 · Perfil KDE

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../m1-configuracao/README.md) · [M2 — Instalador](../m2-instalador/README.md) · [M3 — Programas](../m3-programas/README.md) · [M4 — Atualizador](../m4-atualizador/README.md) · [M5 — Guardião](../m5-guardiao/README.md) · [M6 — Perfil KDE](README.md) · [M7 — Linux invisível](../m7-linux/README.md) · [M8 — Compatibilidade isolada](../m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** a cara do sistema: desktop limpo, login simples e dois cliques abre.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Responsabilidade: desktop limpo em **sessão Wayland desde o nascimento** (Plasma 6.8.4 é só Wayland; login **SDDM sob KWin Wayland** — D23/RF-68): barra, menu de programas, relógio, poucos ícones. Nunca prometer sessão X11. Contrato e circuito na [etapa 5](../../docs/etapas/etapa-05-projeto-logico.md) e em [circuito do módulo](../../docs/circuitos/01-boot-e-login.md) e [índice de circuitos](../../docs/circuitos/README.md). Estado: especificado; implementação por entrega da etapa 7. Login da conta única comum e janela de elevação com frase simples (D19); circuito em [09-contas-e-seguranca.md](../../docs/circuitos/09-contas-e-seguranca.md).

```mermaid
flowchart LR
    N0["Login conta única<br/>SDDM sob KWin Wayland"] --> N1["Desktop limpo Wayland"]
    N1 --> N2["Dois cliques"]
    N2 --> N3["Elevação só da ação"]
```

Passagem do bootloader amigável ao login deve ser limpa, sem texto técnico nem quebra da sessão Wayland (D25/RF-71).

Porta do especialista (D38/RF-77): este módulo cumpre sua parte da casca lacrada — usuário comum não instala na base, tudo isolado por cima; pessoa experiente só por caminho técnico deliberado, com mensagem clara, cancelar visível, confirmação expressa, registro e ponto de volta. Sem confirmação expressa, nada entra.
