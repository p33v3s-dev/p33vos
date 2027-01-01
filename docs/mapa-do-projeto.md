# Mapa completo do projeto P33VOS

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Programas](../src/m3-programas/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](circuitos/README.md).

> [!TIP]
> **Em uma frase:** cada pasta e cada arquivo do projeto, o que é e para que serve, sem nada escondido.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Cada pasta e cada arquivo: o que é, para que serve, quem gera e se pode editar à mão. Gerado por `scripts/conferir-projeto.py`; cobertura conferida a cada entrega.

## Referência dos módulos (M1–M8) — o que é cada M

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../src/m1-configuracao/README.md) | [circuitos/01-boot-e-login.md](circuitos/01-boot-e-login.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por pkgbase) e criam a conta única comum | [`src/m2-instalador/`](../src/m2-instalador/README.md) | [circuitos/02-instalador.md](circuitos/02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../src/m3-programas/README.md) | [circuitos/05-atualizacao.md](circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo pkgbase, sem senha nem clique, com ponto de volta ZFS e volta atrás | [`src/m4-atualizador/`](../src/m4-atualizador/README.md) | [circuitos/05-atualizacao.md](circuitos/05-atualizacao.md) |
| **M5** | **Guardião** | caixa isolada de cada programa e única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../src/m5-guardiao/README.md) | [circuitos/03-home-isolada-guardiao.md](circuitos/03-home-isolada-guardiao.md) |
| **M6** | **Perfil KDE** | desktop limpo em sessão Wayland (SDDM sob KWin Wayland), login e janela de elevação com frase simples; dois cliques abre | [`src/m6-perfil-kde/`](../src/m6-perfil-kde/README.md) | [circuitos/01-boot-e-login.md](circuitos/01-boot-e-login.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado | [`src/m7-linux/`](../src/m7-linux/README.md) | [circuitos/06-linux.md](circuitos/06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; Wayland direto por padrão, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../src/m8-compatibilidade/README.md) | [circuitos/08-compatibilidade.md](circuitos/08-compatibilidade.md) |

## Pastas

- `.` — raiz limpa
- `.github/` — ver COMUNIDADE.md da pasta
- `assets/` — ver README da pasta
- `assets/conceito/` — ver README da pasta
- `docs/` — ver README da pasta
- `docs/arquitetura/` — ver README da pasta
- `docs/circuitos/` — ver README da pasta
- `docs/conceito/` — ver README da pasta
- `docs/entregas/mvp-liga-e-entra/` — ver README da pasta
- `docs/etapas/` — ver README da pasta
- `docs/governanca-e-qualidade/` — ver README da pasta
- `docs/manual/` — ver README da pasta
- `scripts/` — ver README da pasta
- `src/` — ver README da pasta
- `src/m1-configuracao/` — ver README da pasta
- `src/m1-configuracao/camada/boot/loader.conf.d/` — ver README da pasta
- `src/m1-configuracao/camada/etc/rc.conf.d/` — ver README da pasta
- `src/m2-instalador/` — ver README da pasta
- `src/m3-programas/` — ver README da pasta
- `src/m4-atualizador/` — ver README da pasta
- `src/m5-guardiao/` — ver README da pasta
- `src/m6-perfil-kde/` — ver README da pasta
- `src/m6-perfil-kde/perfil/` — ver README da pasta
- `src/m7-linux/` — ver README da pasta
- `src/m8-compatibilidade/` — ver README da pasta
- `tests/` — ver README da pasta

## Arquivos

| Arquivo | O que é / para que serve | Editar à mão? |
|---|---|---|
| `.github/COMUNIDADE.md` | comunidade/CI | sim |
| `.github/CONTRIBUTING.md` | comunidade/CI | sim |
| `.github/SECURITY.md` | comunidade/CI | sim |
| `.gitignore` | artefatos fora do repo | sim |
| `AGENTS.md` | regras de replicação | sim |
| `CHANGELOG.md` | histórico Keep a Changelog | sim |
| `LICENSE` | BSD 2-Clause | sim |
| `README.md` | visão geral, telas, faz/não faz, limitações | sim |
| `assets/README.md` | guia da pasta | sim |
| `assets/conceito/README.md` | guia da pasta | sim |
| `assets/conceito/bootloader-amigavel-v1.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/bootloader-amigavel-v2.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/circuito-completo-v5.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/circuito-completo-v6.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/conceito-home-isolada.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/conceito-p33vos-v3.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/conceito-p33vos-v4.png` | arte conceitual própria (nunca substituir) | sim |
| `assets/conceito/fluxograma-completo-v1.png` | arte conceitual própria (nunca substituir) | sim |
| `docs/README.md` | guia da pasta | sim |
| `docs/arquitetura/README.md` | guia da pasta | sim |
| `docs/arquitetura/circuitos-logicos.md` | arquitetura e modelo de fork suave (sistema derivado) | sim |
| `docs/arquitetura/modelo-sistema-proprio.md` | fork suave (sistema derivado), atualizações oficiais (D24) | sim |
| `docs/circuitos/00-circuito-geral.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/01-boot-e-login.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/02-instalador.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/03-home-isolada-guardiao.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/04-sincronizacao.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/05-atualizacao.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/06-linux.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/07-contratos-e-fronteiras.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/08-compatibilidade.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/09-contas-e-seguranca.md` | circuito do projeto (parte dedicada) | sim |
| `docs/circuitos/README.md` | guia da pasta | sim |
| `docs/circuitos/fluxograma-completo.md` | circuito do projeto (parte dedicada) | sim |
| `docs/conceito/README.md` | guia da pasta | sim |
| `docs/conceito/home-isolada.md` | documentação do projeto | sim |
| `docs/entregas/mvp-liga-e-entra/README.md` | guia da pasta | sim |
| `docs/entregas/mvp-liga-e-entra/como-testar.md` | documentação do projeto | sim |
| `docs/entregas/mvp-liga-e-entra/tela-boot-mvp.png` | arte conceitual própria (nunca substituir) | sim |
| `docs/etapas/README.md` | guia da pasta | sim |
| `docs/etapas/etapa-01-ideia-e-objetivo.md` | documento de etapa da metodologia | sim |
| `docs/etapas/etapa-02-pesquisa.md` | documento de etapa da metodologia | sim |
| `docs/etapas/etapa-03-requisitos.md` | documento de etapa da metodologia | sim |
| `docs/etapas/etapa-04-projeto-conceitual.md` | documento de etapa da metodologia | sim |
| `docs/etapas/etapa-05-projeto-logico.md` | documento de etapa da metodologia | sim |
| `docs/etapas/etapa-06-projeto-fisico.md` | documento de etapa da metodologia | sim |
| `docs/etapas/etapa-07-planejamento.md` | documento de etapa da metodologia | sim |
| `docs/governanca-e-qualidade/README.md` | guia da pasta | sim |
| `docs/governanca-e-qualidade/acessibilidade-e-idiomas.md` | governança e qualidade (grande empresa) | sim |
| `docs/governanca-e-qualidade/qualidade-e-testes.md` | governança e qualidade (grande empresa) | sim |
| `docs/governanca-e-qualidade/rastreabilidade.md` | governança e qualidade (grande empresa) | sim |
| `docs/governanca-e-qualidade/riscos.md` | governança e qualidade (grande empresa) | sim |
| `docs/governanca-e-qualidade/seguranca-e-privacidade.md` | governança e qualidade (grande empresa) | sim |
| `docs/governanca-e-qualidade/suporte-e-manutencao.md` | governança e qualidade (grande empresa) | sim |
| `docs/governanca-e-qualidade/versionamento-e-releases.md` | governança e qualidade (grande empresa) | sim |
| `docs/manual/README.md` | guia da pasta | sim |
| `docs/mapa-do-projeto.md` | documentação do projeto | não — gerado por script |
| `scripts/README.md` | guia da pasta | sim |
| `scripts/conferir-projeto.py` | automação comentada em português | sim |
| `scripts/gerar-iso-mvp.sh` | automação comentada em português | sim |
| `src/README.md` | guia da pasta | sim |
| `src/m1-configuracao/README.md` | guia da pasta | sim |
| `src/m1-configuracao/camada/boot/loader.conf.d/p33vos.conf` | módulo da nossa camada | sim |
| `src/m1-configuracao/camada/etc/rc.conf.d/p33vos` | módulo da nossa camada | sim |
| `src/m2-instalador/README.md` | guia da pasta | sim |
| `src/m3-programas/README.md` | guia da pasta | sim |
| `src/m4-atualizador/README.md` | guia da pasta | sim |
| `src/m5-guardiao/README.md` | guia da pasta | sim |
| `src/m6-perfil-kde/README.md` | guia da pasta | sim |
| `src/m6-perfil-kde/perfil/README.md` | guia da pasta | sim |
| `src/m7-linux/README.md` | guia da pasta | sim |
| `src/m8-compatibilidade/README.md` | guia da pasta | sim |
| `tests/README.md` | guia da pasta | sim |
| `versoes.md` | versões fixadas com fonte e hash | sim |

## O projeto em um desenho

```mermaid
flowchart TB
    R["Raiz: README, AGENTS, LICENSE"] --> D["docs: etapas, circuitos, manual"]
    R --> S["src: M1 Configuração · M2 Instalador (pkgbase) · M3 Programas · M4 Atualizador (pkgbase)<br/>M5 Guardião · M6 Perfil KDE (Wayland) · M7 Linux invisível · M8 compatibilidade isolada (Wayland direto; Xwayland automático)"]
    R --> A["assets: artes próprias"]
    D --> C["circuitos 00–09 com diagramas"]
    S --> B["Base FreeBSD oficial — correção troca a base"]
```

Total: 74 arquivos, 26 pastas (contando a raiz). Fora do repositório de propósito: `build/` e ISO (asset de release, sem compactar).
