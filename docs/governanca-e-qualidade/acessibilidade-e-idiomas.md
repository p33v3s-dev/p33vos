# Acessibilidade e idiomas

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o sistema tem que ser fácil de ver, ouvir, navegar e entender, em português primeiro.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Simples para quem só quer usar inclui quem enxerga, ouve, digita ou lê com dificuldade — e quem não lê português. Escopo honesto: acessibilidade básica provada nas telas principais primeiro, crescendo por entrega, sem prometer o que não foi testado.

- **Visão:** fonte legível e ampliável, contraste alto, nada só por cor (ícone + texto), foco de teclado visível.
- **Teclado:** instalar, entrar, abrir, atualizar e sincronizar sem mouse nas telas principais.
- **Linguagem:** frases curtas de gente, zero jargão para o leigo, glossário no manual.
- **Idiomas:** português claro é a língua de origem da interface e da documentação; textos da nossa camada nascem preparados para tradução (sem frase colada em imagem), espanhol é o próximo idioma natural do projeto; idioma do sistema não muda o isolamento nem as permissões.
- **Prova:** conferência das telas principais com teclado, fonte ampliada e contraste a cada release, **na sessão Wayland real** (login SDDM sob KWin Wayland e desktop; D23) — acessibilidade que só funciona na sessão antiga não conta; limitação conhecida entra no README/manual, nunca escondida.

```mermaid
flowchart LR
    T["Tela principal"] --> V["Fonte legível<br/>e contraste"]
    T --> K["Teclado completo"]
    T --> L["Frase simples<br/>traduzível"]
    V & K & L --> U["Pessoa usa<br/>sem ajuda técnica"]
```

No bootloader amigável, menu do Esc é navegável só por teclado, com frases simples e contraste alto; detalhes técnicos ficam atrás de “Ver detalhes”.
