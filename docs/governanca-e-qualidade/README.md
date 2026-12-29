# Governança e qualidade — índice

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** as regras que mantêm o projeto profissional: risco, teste, segurança e volta atrás.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Parte do projeto que garante padrão de grande empresa sem inventar prática: cada documento abaixo amarra uma frente (riscos, qualidade, segurança, acessibilidade/idiomas, suporte, releases, rastreabilidade) aos requisitos e circuitos já aprovados. Nada aqui cria promessa nova: organiza, mede e prova o que já foi decidido.

| Documento | Pergunta que responde |
|---|---|
| [riscos.md](riscos.md) | O que pode dar errado, com que impacto e qual é o plano? |
| [qualidade-e-testes.md](qualidade-e-testes.md) | Como provamos que funciona antes de publicar? |
| [seguranca-e-privacidade.md](seguranca-e-privacidade.md) | Como protegemos a pessoa e os dados dela? |
| [acessibilidade-e-idiomas.md](acessibilidade-e-idiomas.md) | Quem consegue usar, em que idioma e com que ajuda? |
| [suporte-e-manutencao.md](suporte-e-manutencao.md) | Quem cuida do quê depois que sai, e por quanto tempo? |
| [versionamento-e-releases.md](versionamento-e-releases.md) | Como sai versão nova e como volta atrás? |
| [rastreabilidade.md](rastreabilidade.md) | Cada decisão virou requisito, circuito, módulo e prova? |

```mermaid
flowchart TB
    G["Governança e qualidade"] --> R["Riscos"]
    G --> Q["Qualidade e testes"]
    G --> S["Segurança e privacidade"]
    G --> A["Acessibilidade e idiomas"]
    G --> U["Suporte e manutenção"]
    G --> V["Versionamento e releases"]
    G --> T["Rastreabilidade"]
    R & Q & S & A & U & V & T --> P["Publicar só verificado,<br/>com volta atrás"]
```

