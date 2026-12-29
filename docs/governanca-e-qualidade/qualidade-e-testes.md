# Qualidade e testes

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** nada publica sem passar nos testes; quebrou, volta atrás.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Qualidade aqui é prova, não adjetivo: nada publica sem teste registrado e volta atrás conhecida. Pirâmide de testes adaptada ao tamanho do projeto de aprendizagem.

| Nível | O que prova | Quando roda |
|---|---|---|
| Conferência automática | Links, referência M1–M8, diagramas, mapa, vazamento | Toda entrega (`scripts/conferir-projeto.py`) |
| Teste de módulo | Cada módulo cumpre seu contrato e fronteiras | Toda mudança no módulo |
| Teste de circuito | Fluxo inteiro: instalar, entrar, dois cliques, sincronizar, atualizar e voltar | Toda entrega que toca o circuito |
| Teste em VM | ISO real liga e entra; atualização quebrada volta atrás | Toda release |
| Roteiro leigo | Pessoa sem informática instala/abre/desinstala sem ajuda técnica | Toda tela nova ou mudada |
| Lista honesta | Linux, .exe/.msi e hardware: só entra o provado, incluindo Wayland direto e Xwayland automático (tela/GPU/captura) | Toda release |
| Premissas oficiais | Método da base (pkgbase), sessão gráfica (Wayland) e datas de suporte reconferidos nas fontes oficiais | Toda troca de base (RNF-19) |
| Troca de base do fork suave | Base oficial nova + camada + módulos separados + remendos ainda justificados; boot, circuitos e regressão automáticos; inventário sem divergência silenciosa | Toda base/correção oficial (RF-69/RF-70) |

Portões de qualidade: CI/conferidor verde, teste automático de troca de base verde, captura real comparada ao conceito, SHA256 da ISO, changelog e mapa atualizados, aprovação do criador sobre o artefato testado. Falhou um portão, não publica — corrige ou volta atrás.

```mermaid
flowchart TB
    A["Conferência automática"] --> B["Teste de módulo"]
    B --> C["Teste de circuito"]
    C --> D["ISO real em VM"]
    D --> E["Roteiro leigo"]
    E --> F{"Todos verdes?"}
    F -->|"sim"| G["Mostrar ao criador"]
    F -->|"não"| H["Corrigir ou voltar atrás"]
    H --> A
```

Portão do bootloader amigável: logo animada sem log normal, Esc/menu simples por teclado, voltar versão, login limpo e firmware declarado — repetir a cada base nova.

Defesa em camadas (D30/RF-74): programa malicioso simulado instalado como leigo deve ficar contido no contêiner, sem ler home oficial/outra caixa, sem elevar, sem alterar a base lacrada; desinstalar remove tudo; volta ao ponto limpo preserva o cofre; correção oficial simulada não espera peça nossa.

## Portão ZFS resiliente e desempenho (D39/RF-78/RNF-22)

Toda entrega prova desligamentos bruscos repetidos em VM, detecção de corrupção induzida, volta ao ponto limpo sem perder o cofre e desempenho medido/publicado. Falhou integridade ou houve regressão perceptível sem ajuste explicado: não publica.
