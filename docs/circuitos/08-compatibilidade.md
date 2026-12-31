# Circuito de compatibilidade — compatibilidade isolada, .exe/.msi com dois cliques — M8, Compatibilidade isolada

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** programa .exe/.msi instala com dois cliques, isolado, sem você nunca ver o Wine.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisão D17 no `AGENTS.md`,
D-16 na etapa 1); caminho gráfico aprovado em 2026-12-29 (D34/D-31):
**Wayland direto por padrão, Xwayland automático só se o programa exigir**. Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-53…RF-57, RF-68 e RF-76 (Wayland direto por padrão;
> Xwayland automático só se o programa exigir) na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Programa .exe/.msi roda sem a pessoa saber que existe tradutor: o **Wine fica
escondido na nossa camada, configurado de fábrica**, e nunca aparece para
quem só quer usar. Dois cliques num `.exe` ou `.msi` instala **isolado no
contêiner da aplicação**, cria ícone e abre como programa comum, com a
janela em **Wayland direto por padrão** na sessão Wayland do M6 — Perfil KDE, com **Xwayland automático só se o programa exigir** (o Plasma 6.8
não tem sessão X11; D23/RF-68). Nenhuma tela, pergunta técnica ou erro do
Wine chega à pessoa leiga. Kernel,
bootloader e base são oficiais do fabricante, nunca fork divergente (D24).

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](03-home-isolada-guardiao.md) · [04 sincronização](04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](01-boot-e-login.md) · [09 contas](09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](08-compatibilidade.md) |


## Diagrama

```mermaid
flowchart TB
    A["Dois cliques num .exe ou .msi"] --> B{"Lista honesta:<br/>funciona?"}
    B -->|sim / ressalva| C["compatibilidade isolada<br/>configurado de fábrica"]
    B -->|não / não testado| D["Mensagem simples antes<br/>sem erro do Wine"]
    C --> E["Instala isolado no<br/>contêiner da aplicação"]
    E --> F["Primeira abertura:<br/>Wayland direto por padrão"]
    F --> K{"Janela, tela e resposta<br/>funcionam?"}
    K -->|sim| L["Guarda no contêiner:<br/>Wayland direto"]
    K -->|não / programa exige| M["Troca sozinho para<br/>Xwayland e guarda no contêiner"]
    L --> N["Abre como programa comum<br/>pessoa nunca vê a escolha"]
    M --> N
    N --> G["Desinstalar = remover<br/>o contêiner"]
    D -.-> H{"Usuário tem licença<br/>do sistema de terceiro?"}
    H -->|sim| I["VM de sistema proprietário de terceiro<br/>com a licença dele"]
    H -->|não| J["Não distribui sistema de terceiro<br/>nem material do fabricante dele"]
```

## Passo a passo (pessoa leiga)

1. Dois cliques no `.exe` ou `.msi` baixado. Nenhuma pergunta técnica.
2. O sistema consulta a **lista honesta** (funciona / ressalva / não
   funciona / não testado, com versão e data). Se não funciona, avisa
   **antes**, em linguagem simples — nunca um erro do Wine na cara da pessoa.
3. O Wine, escondido e já configurado, instala o programa **isolado no
   contêiner da aplicação**: ele não enxerga outras aplicações nem a home
   oficial; arquivo só atravessa pela sincronização aprovada (circuito 04).
   Instalador que peça driver, serviço interno, reinício do sistema de
   terceiro ou acesso fora da caixa não recebe esses poderes: ou funciona
   contido, ou a lista honesta barra antes com explicação simples.
   Arquitetura incompatível e instalador corrompido também barram antes de
   criar ícone. Atualizar/reinstalar reconhece o mesmo programa e preserva
   arquivos/caixa conforme a escolha da pessoa, sem duplicar dono.
4. Cria o ícone (área de trabalho/menu) e abre como qualquer outro programa.
   Por trás, nasce em **Wayland direto por padrão**; na **primeira abertura**
   o sistema detecta sozinho se janela, tela e resposta funcionam. Se o
   programa exigir a ponte, troca para **Xwayland automaticamente**, guarda
   a escolha **no contêiner da aplicação** e nas próximas aberturas já entra
   no caminho certo. Após **atualização do Wine**, retesta em segundo plano
   e volta ao Wayland direto se ele passar a funcionar. Para a pessoa, a
   experiência é só: baixou, dois cliques, abriu — ela **nunca vê nem
   escolhe** Wayland/Xwayland.
5. **Desinstalar é remover o contêiner**, perguntando antes, em linguagem
   simples, se guarda os arquivos salvos.

## Caminho gráfico: direto primeiro, ponte só se exigir (D34/RF-76)

- **Padrão:** Wayland direto, sem ponte, para todo programa .exe/.msi novo.
- **Detecção automática:** só na primeira abertura (e no reteste após
  atualizar o Wine), conferindo janela visível, tela/resposta e ausência de
  erro do caminho direto; nada disso aparece para a pessoa comum.
- **Reserva:** se o programa exigir Xwayland, a troca é automática e a
  escolha fica **guardada no contêiner dele** — desinstalar remove a escolha
  junto; outro programa não herda a decisão.
- **Reteste:** atualização do Wine invalida a escolha antiga para reteste
  seguro; se o direto passar, volta a ser o caminho; se falhar, mantém a
  ponte sem pergunta técnica.
- **Prova:** a lista honesta registra, por programa e versão, caminho
  provado (direto ou ponte) e testes de **tela, GPU e captura**; caminho não
  provado não é anunciado. Terminal avançado pode mostrar o caminho para
  suporte, atrás de confirmação.


## VM de sistema proprietário de terceiro: só com licença do usuário


Compatibilidade quase total pede esse sistema de verdade em VM invisível, igual
ao circuito Linux — mas esse sistema é pago e licenciado pelo fabricante dele.
**Nunca distribuímos sistema proprietário de terceiro nem material do fabricante dele** dentro do P33VOS. Quem
tiver a própria licença pode usá-la nesse caminho, com o sistema ajudando a
instalar; sem licença, vale o compatibilidade isolada com a lista honesta.

## Usuário avançado: terminal específico

Atrás de confirmação explícita, nunca por acidente: terminal do contêiner
da aplicação .exe/.msi (e, havendo VM licenciada, dela), para suporte e
curiosidade. Não alcança a home oficial e tem **ponto de volta** para
desfazer mexida de suporte sem reinstalar nada. Só aqui o Wine pode aparecer
pelo nome.

## Falhas e volta atrás

- Programa que não funciona ou ainda não foi testado no Wine: mensagem
  simples antes de bagunçar, sem erro técnico cru e sem prometer que vai
  funcionar; nada fica instalado pela metade. “Não testado” nunca é
  apresentado como “funciona”, conforme RF-55.
- Rede e dispositivos seguem portas fechadas por padrão (circuito 03);
  quando aprovados, valem só para aquele contêiner.
- Instalação interrompida: contêiner incompleto é removido ou restaurado do
  ponto de volta; o sistema continua usável.
- Limites honestos: compatibilidade do Wine é parcial por natureza — jogo
  pesado, programa que exige driver/serviço interno do sistema de terceiro e proteção
  anticópia tendem a não funcionar. **Lista honesta** obrigatória, com
  **teste próprio de Wayland direto/Xwayland automático** (compartilhamento de tela, GPU e captura
  são os pontos sensíveis desse caminho); nunca prometer "todo programa
  programas .exe/.msi" nem sessão X11.

## Contratos e o que nunca pode

- Nunca mostrar tela, nome ou erro do Wine para a pessoa comum.
- Nunca distribuir sistema proprietário de terceiro, chave ou qualquer material do fabricante de terceiro.
- Nunca furar o cofre: contêiner e terminal não alcançam a home oficial.
- Nunca mexer em kernel/bootloader/base para "fazer caber" um programa.
- Nunca anunciar programa sem o teste de Wayland direto/Xwayland automático na lista honesta (RI-27).
- Nunca colocar Xwayland como padrão do Wine nem mostrar/pedir essa escolha à pessoa comum (D34/RI-34).

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-53…RF-57, RF-68, RF-76; RI-22, RI-23, RI-27, RI-34; CU-13/CU-18 | `.exe`/`.msi` de teste da lista instala e abre só com dois cliques, sem nenhuma tela do Wine; programa fora da lista é barrado antes com mensagem simples; contêiner não vê home oficial nem vizinho; desinstalar remove sem resto perguntando guardar arquivos; terminal pede confirmação e ponto de volta restaura; nenhum material do fabricante de terceiro no repositório/ISO; lista honesta confere com testes, incluindo primeira abertura em Wayland direto, detecção/troca automática para Xwayland quando exigido, escolha guardada no contêiner, reteste após atualizar o Wine e tela/GPU/captura por caminho |

## Estados do programa .exe/.msi

```mermaid
stateDiagram-v2
    [*] --> Baixado: dois cliques no instalador
    Baixado --> BarradoAntes: lista honesta diz não
    Baixado --> InstalandoIsolado: lista permite
    InstalandoIsolado --> TestandoDireto: primeira abertura em Wayland direto
    TestandoDireto --> ProntoDireto: funciona; escolha no contêiner
    TestandoDireto --> ProntoPonte: exige Xwayland; troca automática
    ProntoDireto --> TestandoDireto: Wine atualizou, retesta
    ProntoPonte --> TestandoDireto: Wine atualizou, retesta
    ProntoDireto --> Removido: desinstalar remove o contêiner
    ProntoPonte --> Removido: desinstalar remove o contêiner
    BarradoAntes --> [*]: mensagem simples
```

Defesa em camadas (D30/RF-74): `.exe`/`.msi` malicioso fica no contêiner dele, sem cofre/admin/base; desinstalar remove contêiner e vírus junto, sem a pessoa ver o Wine.
