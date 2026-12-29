# Circuito Windows — Wine invisível, .exe/.msi com dois cliques — M8, Windows por Wine invisível

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Wine invisível](../../src/m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** programa do Windows instala com dois cliques, isolado, sem você nunca ver o Wine.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisão D17 no `AGENTS.md`,
> D-16 na etapa 1). Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-53…RF-57 e RF-68 (Xwayland) na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Programa Windows roda sem a pessoa saber que existe tradutor: o **Wine fica
escondido na nossa camada, configurado de fábrica**, e nunca aparece para
quem só quer usar. Dois cliques num `.exe` ou `.msi` instala **isolado no
contêiner da aplicação**, cria ícone e abre como programa comum, com a
janela via **Xwayland** na sessão Wayland do M6 — Perfil KDE (o Plasma 6.8
não tem sessão X11; D23/RF-68). Nenhuma tela, pergunta técnica ou erro do
Wine chega à pessoa leiga. Kernel,
bootloader e base são oficiais do fabricante, nunca fork divergente (D24).

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Camada de configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| **M2** | **Instalador gráfico** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](02-instalador.md) |
| **M3** | **Programas de fábrica** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar com um clique pelo **pkgbase**, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](05-atualizacao.md) |
| **M5** | **Guardião da home isolada** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](03-home-isolada-guardiao.md) · [04 sincronização](04-sincronizacao.md) |
| **M6** | **Perfil KDE (desktop e login)** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| **M7** | **Linux por VM invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](06-linux.md) |
| **M8** | **Windows por Wine invisível** | programa Windows (.exe/.msi) com dois cliques, isolado, sem a pessoa ver o Wine; janela via **Xwayland** | [`src/m8-windows/`](../../src/m8-windows/README.md) | [08 Windows](08-windows.md) |


## Diagrama

```mermaid
flowchart TB
    A["Dois cliques num .exe ou .msi"] --> B{"Lista honesta:<br/>funciona?"}
    B -->|sim / ressalva| C["Wine invisível<br/>configurado de fábrica"]
    B -->|não / não testado| D["Mensagem simples antes<br/>sem erro do Wine"]
    C --> E["Instala isolado no<br/>contêiner da aplicação"]
    E --> F["Cria ícone e abre como<br/>programa comum (via Xwayland)"]
    F --> G["Desinstalar = remover<br/>o contêiner"]
    D -.-> H{"Usuário tem licença<br/>do Windows?"}
    H -->|sim| I["VM Windows invisível<br/>com a licença dele"]
    H -->|não| J["Não distribui Windows<br/>nem nada da Microsoft"]
```

## Passo a passo (pessoa leiga)

1. Dois cliques no `.exe` ou `.msi` baixado. Nenhuma pergunta técnica.
2. O sistema consulta a **lista honesta** (funciona / ressalva / não
   funciona / não testado, com versão e data). Se não funciona, avisa
   **antes**, em linguagem simples — nunca um erro do Wine na cara da pessoa.
3. O Wine, escondido e já configurado, instala o programa **isolado no
   contêiner da aplicação**: ele não enxerga outras aplicações nem a home
   oficial; arquivo só atravessa pela sincronização aprovada (circuito 04).
4. Cria o ícone (área de trabalho/menu) e abre como qualquer outro programa
   — por trás, a janela roda via **Xwayland** na sessão Wayland. Para a
   pessoa, a experiência é só: baixou, dois cliques, abriu.
5. **Desinstalar é remover o contêiner**, perguntando antes, em linguagem
   simples, se guarda os arquivos salvos.

## VM Windows: só com licença do usuário

Compatibilidade quase total pede Windows de verdade em VM invisível, igual
ao circuito Linux — mas o Windows é pago e licenciado pela Microsoft.
**Nunca distribuímos Windows nem nada da Microsoft** dentro do P4UOS. Quem
tiver a própria licença pode usá-la nesse caminho, com o sistema ajudando a
instalar; sem licença, vale o Wine invisível com a lista honesta.

## Usuário avançado: terminal específico

Atrás de confirmação explícita, nunca por acidente: terminal do contêiner
da aplicação Windows (e, havendo VM licenciada, dela), para suporte e
curiosidade. Não alcança a home oficial e tem **ponto de volta** para
desfazer mexida de suporte sem reinstalar nada. Só aqui o Wine pode aparecer
pelo nome.

## Falhas e volta atrás

- Programa que não funciona no Wine: mensagem simples antes de bagunçar,
  sem erro técnico cru; nada fica instalado pela metade.
- Instalação interrompida: contêiner incompleto é removido ou restaurado do
  ponto de volta; o sistema continua usável.
- Limites honestos: compatibilidade do Wine é parcial por natureza — jogo
  pesado, programa que exige driver/serviço interno do Windows e proteção
  anticópia tendem a não funcionar. **Lista honesta** obrigatória, com
  **teste próprio de Xwayland** (compartilhamento de tela, GPU e captura
  são os pontos sensíveis desse caminho); nunca prometer "todo programa
  Windows" nem sessão X11.

## Contratos e o que nunca pode

- Nunca mostrar tela, nome ou erro do Wine para a pessoa comum.
- Nunca distribuir Windows, chave ou qualquer material da Microsoft.
- Nunca furar o cofre: contêiner e terminal não alcançam a home oficial.
- Nunca mexer em kernel/bootloader/base para "fazer caber" um programa.
- Nunca anunciar programa sem o teste de Xwayland na lista honesta (RI-27).

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-53…RF-57, RF-68; RI-22, RI-23, RI-27 | `.exe`/`.msi` de teste da lista instala e abre só com dois cliques, sem nenhuma tela do Wine; programa fora da lista é barrado antes com mensagem simples; contêiner não vê home oficial nem vizinho; desinstalar remove sem resto perguntando guardar arquivos; terminal pede confirmação e ponto de volta restaura; nenhum material Microsoft no repositório/ISO; lista honesta confere com testes, incluindo Xwayland (tela/GPU/captura) |

## Estados do programa Windows

```mermaid
stateDiagram-v2
    [*] --> Baixado: dois cliques no instalador
    Baixado --> BarradoAntes: lista honesta diz não
    Baixado --> InstalandoIsolado: lista permite
    InstalandoIsolado --> Pronto: ícone criado, Wine invisível
    Pronto --> Removido: desinstalar remove o contêiner
    BarradoAntes --> [*]: mensagem simples
```

Defesa em camadas (D30/RF-74): `.exe`/`.msi` malicioso fica no contêiner dele, sem cofre/admin/base; desinstalar remove contêiner e vírus junto, sem a pessoa ver o Wine.
