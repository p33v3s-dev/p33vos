# P33VOS (codinome forte) — nome oficial elegante em aberto

> **Referência dos módulos (M1–M8):** [M1 — Configuração](src/m1-configuracao/README.md) · [M2 — Instalador](src/m2-instalador/README.md) · [M3 — Programas](src/m3-programas/README.md) · [M4 — Atualizador](src/m4-atualizador/README.md) · [M5 — Guardião](src/m5-guardiao/README.md) · [M6 — Perfil KDE](src/m6-perfil-kde/README.md) · [M7 — Linux invisível](src/m7-linux/README.md) · [M8 — Compatibilidade isolada](src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** o P33VOS é um sistema simples para quem só quer usar, privado por desenho e nosso sem perder o suporte do FreeBSD oficial.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Estado: projeto conceitual atual aprovado; criação ainda não.** Etapas 1 a 7 escritas e
> coerentes; o criador aprovou **só o projeto conceitual atual em
> 2027-01-01 (D48)** — aprovação original em 2026-12-28 e ajustes
> posteriores aprovados um a um. As **etapas 5–7 e a criação do sistema
> continuam esperando um “pode” separado** do criador. MVP "liga e entra"
> local, boot provado em QEMU, aguardando teste; nenhuma implementação
> nova antes desse “pode” separado. **P33VOS é o codinome forte** da família P33V3S (D41): o **nome oficial elegante está em aberto**, para escolha futura do criador com **checagem de marca antes de fechar**. O desenho não depende do nome — circuitos, módulos e segurança continuam os mesmos quando o nome definitivo chegar; o repositório é `p33v3s-dev/p33vos` (renomeado em 2026-12-31 por ordem do criador; o endereço antigo redireciona).

Um sistema de desktop para o dia a dia, **simples para quem só quer usar**, construído
como **fork suave (sistema derivado) do FreeBSD oficial**: cópia nossa sempre
colada na base oficial — kernel, bootloader e base do fabricante — assim o
suporte do fabricante continua valendo e correção/versão nova dele é trazida
para dentro, com nossas peças reaplicadas e testadas. É um **sistema próprio**
sem virar fork divergente: mudanças complexas moram na nossa camada ou em módulos
separados nas portas oficiais do kernel; remendo só mínimo, isolado e
inevitável, inventariado e testado a cada base nova. A nossa parte é uma
camada por cima: configuração pronta, desktop KDE limpo em
**sessão Wayland**, instalador gráfico que instala a base por **pkgbase**
(método recomendado do fabricante), atualização automática total, sem senha pelo
mesmo caminho, programas selecionados de fábrica (**sem loja** — D31),
compatibilidade com programas Linux já configurada e a **home isolada**, que
protege os arquivos do usuário de cada programa.

> **Produto principal em qualidade (D29):** nível de excelência absoluto
> em desenho e documentação, com auditoria completa arquivo a arquivo —
> sem promessa comercial inventada e sem apagar limites honestos.

> **🛡️ Defesa em camadas contra vírus (D30):** mesmo que a pessoa leiga
> instale um vírus, ele nasce **preso na caixa isolada**, sem ver a home
> oficial, sem poder de administrador e sem tocar na base lacrada;
> desinstalar remove o contêiner e o vírus junto, com ponto de volta limpo
> e atualização oficial rápida. **Impossível absoluto não existe** — a
> promessa é vírus preso sem comprometer o sistema. Detalhe no
> [circuito 09](docs/circuitos/09-contas-e-seguranca.md) e em
> [segurança e privacidade](docs/governanca-e-qualidade/seguranca-e-privacidade.md).

> **🎨 Ambiente gráfico único e original (D40):** KDE oficial por baixo; tema de janelas, ícones, fontes, cores, login, menu de programas e animações nossos, criados do zero, diferentes de tudo e super agradáveis. Conceito visual aprovado pelo criador **tela por tela** antes de virar tema, e **captura real** comparada ao conceito antes de publicar. Nada copiado de terceiro.
>
> **💾 ZFS resiliente, grande diferencial (D39):** integridade conferida, último estado íntegro após desligamentos bruscos repetidos, pontos de volta e desempenho medido/publicado por entrega — compressão leve, cache inteligente e verificação profunda em hora ociosa. Snapshot não é backup e falha física continua limite honesto.
>
> **🔐 Porta do especialista (D38):** a base FreeBSD é só a casca lacrada do sistema — o usuário comum **não instala nada nela** (tudo
> isolado por cima); pessoa experiente só por caminho técnico deliberado,
> com **mensagem clara**, risco, **cancelar visível** e confirmação expressa: sem ela, nada entra. Detalhe no
> [circuito 09](docs/circuitos/09-contas-e-seguranca.md).

O propósito é duplo: **aprender** (é um projeto de aprendizado, não um produto
para vender) e **popularizar o FreeBSD** com um sistema que qualquer pessoa
consiga instalar e usar em casa, do jeito que já conhece de um desktop comum.

![Imagem conceitual do P33VOS — as 4 telas](assets/conceito/conceito-p33vos-v4.png)

> **📐 Projeto conceitual:** [etapa 4 — projeto conceitual](docs/etapas/etapa-04-projeto-conceitual.md)
> — o **centro do projeto** (refeito em 2026-12-29, D32): sumário executivo,
> princípios, domínio, atores, glossário, C4, casos de uso, experiência,
> home isolada/defesa em camadas, compatibilidade sem loja e a matriz
> honesta de viabilidade. **Versão atual aprovada pelo criador em 2027-01-01 (D48), só o conceitual; criação ainda não, etapas 5–7 esperando “pode” separado.**
>
> **🧩 Projeto lógico:** [etapa 5 — projeto lógico](docs/etapas/etapa-05-projeto-logico.md)
> — módulos M1–M8, contratos, fluxos, ADRs e
> [circuitos completos](docs/circuitos/README.md) — parte dedicada,
> um documento por circuito.
>
> **🔌 Circuitos do projeto:** [docs/circuitos/](docs/circuitos/README.md)
> — parte dedicada só para os circuitos: geral, boot/login, instalador,
> home isolada/Guardião, sincronização, atualização, Linux, contratos, programas .exe/.msi
> e contas/segurança,
> cada um com diagrama, passo a passo e rastreabilidade.
>
> **🏗️ Projeto físico:** [etapa 6 — projeto físico](docs/etapas/etapa-06-projeto-fisico.md)
> — tecnologias e versões fixadas, pastas, build da ISO sobre a base oficial,
> pacotes selecionados, segurança e plano de testes.
>
> **🗓️ Planejamento:** [etapa 7 — planejamento](docs/etapas/etapa-07-planejamento.md)
> — entregas pequenas, critérios de aceite e publicação, incluindo o
> **plano em partes** aprovado em 2026-12-28: instalador nosso sobre
> ferramentas oficiais → **bootloader amigável** (cara nossa sobre o
> oficial) → kernel configurado/módulos separados, base completa e oficial,
> em fork suave, sem suporte eterno nosso.
> **Nada se cria antes de estar tudo redondo e aprovado.**
>
> **🧭 Fork suave (sistema derivado), suporte oficial mantido (D24):** [modelo de fork suave (sistema derivado)](docs/arquitetura/modelo-sistema-proprio.md)
> — mudanças complexas na camada/módulos separados, remendo mínimo isolado
> só quando inevitável, contribuição ao fabricante e correção oficial
> trocando a base com teste automático, em fork suave, sem suporte eterno.
>
> **📖 Manual para leigo:** [manual do P33VOS](docs/manual/README.md) —
> o sistema explicado em linguagem simples, com ordem de leitura.

![Circuito completo do P33VOS](assets/conceito/circuito-completo-v6.png)

![Bootloader amigável do P33VOS](assets/conceito/bootloader-amigavel-v2.png)

## O sistema em um desenho

```mermaid
flowchart TB
    U["Usuário comum<br/>uma conta só, dois cliques"] --> C["Nossa camada<br/>instalador pkgbase · KDE Wayland · sem loja<br/>Guardião · Linux e programas .exe/.msi invisíveis (Wine em Wayland direto)"]
    C --> B["Base FreeBSD oficial<br/>base oficial colada · pkgbase<br/>correção oficial troca a base"]
    C --> H[("Home oficial — o cofre")]
    C --> I[("Programas isolados<br/>sem admin, sem ver o cofre")]
    U -.->|"senha só no momento certo"| C
```

Diagramas assim, em Mermaid versionado, acompanham cada tema da
documentação — circuitos, etapas e manual — para entender vendo.

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](src/m1-configuracao/README.md) | [01 boot e login](docs/circuitos/01-boot-e-login.md) · [09 contas](docs/circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**, método recomendado) e criam a conta única comum | [`src/m2-instalador/`](src/m2-instalador/README.md) | [02 instalador](docs/circuitos/02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](src/m3-programas/README.md) | [05 atualização](docs/circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](src/m4-atualizador/README.md) | [05 atualização](docs/circuitos/05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](src/m5-guardiao/README.md) | [03 home isolada](docs/circuitos/03-home-isolada-guardiao.md) · [04 sincronização](docs/circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](src/m6-perfil-kde/README.md) | [01 boot e login](docs/circuitos/01-boot-e-login.md) · [09 contas](docs/circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](src/m7-linux/README.md) | [06 Linux](docs/circuitos/06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](src/m8-compatibilidade/README.md) | [08 compatibilidade](docs/circuitos/08-compatibilidade.md) |


## Estrutura do projeto

Raiz limpa (README, LICENSE, AGENTS, CHANGELOG, versoes.md) e pastas por tipo, cada uma
com README próprio — mapa completo em
[`docs/mapa-do-projeto.md`](docs/mapa-do-projeto.md):

- [`docs/etapas/`](docs/etapas/README.md) — metodologia, etapas 1 a 7
- [`docs/conceito/`](docs/conceito/README.md) — home isolada em detalhe
- [`docs/circuitos/`](docs/circuitos/README.md) — parte dedicada de circuitos, um documento por circuito
- [`docs/arquitetura/`](docs/arquitetura/README.md) — apontamento para os circuitos
- [`docs/manual/`](docs/manual/README.md) — manual completo para leigo
- [`docs/governanca-e-qualidade/`](docs/governanca-e-qualidade/README.md) — riscos, qualidade, segurança, acessibilidade, suporte, releases e rastreabilidade
- [`docs/entregas/mvp-liga-e-entra/`](docs/entregas/mvp-liga-e-entra/README.md) — MVP local histórico, aguardando teste
- [`versoes.md`](versoes.md) — versões fixadas, fontes e hashes
- [`src/`](src/README.md) — código da camada por módulo (M1–M8)
- [`assets/conceito/`](assets/conceito/README.md) — imagens conceituais
- [`scripts/`](scripts/README.md) · [`tests/`](tests/README.md) · [`.github/`](.github/COMUNIDADE.md)

## O codinome forte: P33VOS

**P33VOS é o codinome forte** da família P33V3S (D41): o **nome oficial elegante está em aberto**, para escolha futura do criador, digno de distribuição, bonito e comercial, com **checagem formal de marca antes de fechar**. O desenho não depende do nome — circuitos, módulos e segurança continuam os mesmos quando o nome definitivo chegar; o repositório é `p33v3s-dev/p33vos` (renomeado em 2026-12-31 por ordem do criador; o endereço antigo redireciona).

**P33VOS** lê-se a partir de **P33V3S**: o começo da família em leetspeak com **OS** integrado. É codinome/edição forte, não o nome oficial comercial: a grafia com número é difícil de ditar para pessoa comum e a pronúncia pretendida mora perto de marca de terceiro, por isso o nome oficial será elegante e próprio. Checagem de colisão em 2026-12-31 não achou uso exato em software/sistema, com GitHub e `.com` aparentemente livres; busca limpa não é liberação jurídica. O codinome anterior, P4UOS, fica só como registro histórico (D13/D37).
Critérios e registro no [`AGENTS.md`](AGENTS.md), seção 4.

## O que o sistema faz (projetado)

- **Liga sem susto — bootloader amigável**: cara nossa sobre o bootloader
  oficial, logo animada em arte própria e nenhum log no uso normal;
  **Esc** mostra detalhes e menu simples (Continuar, Ver detalhes, Voltar
  à versão anterior, Desligar), com passagem limpa ao login. A tela do
  firmware da máquina pode aparecer antes: limite declarado.
- **Instala por telas gráficas**: instalador guiado (idioma, disco, usuário,
  senha), sem terminal e sem texto assustador.
- **Desktop KDE Plasma limpo em sessão Wayland**: barra embaixo, botão de
  menu de programas, relógio, poucos ícones — e **dois cliques** para abrir programa
  e arquivo. Login **SDDM sob KWin Wayland**; o Plasma 6.8.4 dos pacotes
  oficiais não tem sessão X11, e programa antigo roda via **Xwayland**
  provado na lista honesta.
- **Poucos programas, selecionados a dedo** para o dia a dia (navegador,
  arquivos, documentos, mídia etc. — sem loja), sem entulho pré-instalado.
- **Pessoa comum confortável, sem loja (D31)**: quer programa .exe/.msi, baixa da fonte oficial e instala por dois cliques no `.exe`/`.msi`; quer programa do Linux Debian, baixa da fonte oficial e instala por dois cliques no `.deb` — sempre isolado, sem palavra técnica, sem catálogo/servidor/curadoria nossos para manter.
- **Sem loja; atualização automática total, sem senha**: base e programas atualizam juntos
  pelo **pkgbase** (o método recomendado do fabricante), com **ponto de
  volta ZFS antes** e volta atrás se algo der errado. Correção de segurança
  oficial entra trocando a base e reaplicando nossas peças, com teste
  automático antes de publicar — em **fork suave simples de implementar** (D28)
  (poucas peças separadas, sem mexer no kernel no começo), nunca fork
  divergente nem suporte eterno.
- **Programas Linux com dois cliques, leve e super amigável**: baixou um
  `.deb`, clicou duas vezes e aparece só o nome/desenho do
  programa com um botão grande **Instalar**; barrinha com frases de gente,
  **Pronto!**/**Abrir agora** e ícone criado — nenhuma palavra técnica.
  Por trás, máquina virtual Linux invisível **só com Debian** (base
  **mínima, já vem junto na instalação, pronta de fábrica**, compartilhada
  e dormindo sem gastar memória; outro formato de pacote fora do desenho inicial, sem promessa); cada aplicação isolada no seu contêiner,
  **sem loja** (D-29). Desinstalar remove o contêiner **devolvendo o espaço**,
  perguntando guardar os arquivos. Acompanha **lista honesta** do
  que funciona, com ressalva ou não funciona. Detalhe no
  [circuito Linux](docs/circuitos/06-linux.md).
  A base Debian nasce de **origem oficial verificada**; o sistema
  vigia **nova versão/correção crítica** e refaz a VM com **ponto de volta**
  quando necessário, preservando os programas — **nunca VM velha
  vulnerável esquecida**.
- **Programas .exe/.msi com dois cliques**: baixou um `.exe` ou `.msi`, clicou
  duas vezes e o sistema instala isolado e cria o ícone — o **Wine fica
  escondido, configurado de fábrica**, e você nunca vê tela ou erro dele.
  Acompanha **lista honesta**; VM de sistema proprietário de terceiro só com a sua própria licença, o
  P33VOS nunca distribui sistema proprietário de terceiro. A janela roda em **Wayland direto por padrão**, com Xwayland automático só se o programa exigir (D34), com teste
  próprio na lista honesta (compartilhamento de tela, GPU e captura).
  Detalhe no [circuito de compatibilidade](docs/circuitos/08-compatibilidade.md).
- **Uma conta só, segura sem complicar**: você cria nome e senha na
  instalação e usa o dia a dia como usuário comum, sem poder de
  administrador aberto. Quando algo precisa desse poder, o sistema pede
  sua senha **só naquele momento**, com frase simples, e o poder acaba ao
  terminar. O chefe do sistema (`root`) fica trancado, sem login direto, e
  programa isolado nunca tem poder de administrador. Família pode ter
  contas separadas com cofres próprios; empresa fica como futuro
  registrado, sem pesar para o usuário comum. Detalhe no
  [circuito de contas e segurança](docs/circuitos/09-contas-e-seguranca.md).
- **ZFS resiliente sem sistema arrastado (D39):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.
- **Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).
- **Home isolada nos dois sentidos**: cada programa roda numa pasta própria,
  sem enxergar a home real do usuário; arquivo só entra e sai dali quando o
  usuário escolhe, pela janela de sincronização. A pasta **nasce como cópia
  da estrutura da home principal** — pastas, configurações comuns, fontes,
  tema e idioma — **sem o sensível**: documentos, fotos, senhas, chaves,
  histórico e arquivos pessoais nunca copiam por padrão (lista segura de
  fábrica, ajustável pelo usuário). Resumo na etapa 4 e detalhe em
  [`docs/conceito/home-isolada.md`](docs/conceito/home-isolada.md).

## O que o sistema não faz (não-objetivos)

- **Não é um fork divergente do FreeBSD**: é fork suave (sistema derivado)
  colado na base oficial; não mantém kernel/base próprios afastados em
  paralelo nem suporte eterno. Mudança complexa mora na camada ou em
  módulo separado nas portas oficiais; remendo só mínimo, isolado,
  inevitável, inventariado, testado a cada base e com plano de saída.
- **Não roda "tudo de Linux" nem "tudo em .exe/.msi"**: as camadas de
  compatibilidade têm limites reais, declarados nas listas honestas — sem
  promessa milagrosa, e sem distribuir sistema proprietário de terceiro nem material do fabricante dele.
- **Não promete sessão X11 nem caminho de atualização aposentado**: a
  sessão é Wayland e a base instala/atualiza por pkgbase, os caminhos
  oficiais atuais (conferência de premissas de 2026-12-29, etapa 2).
- **Não é sistema de servidor nem de nicho técnico**: o foco é desktop de uso
  diário para usuário comum; quem quer montar tudo à mão usa o FreeBSD puro.
- **Não começa por empresa**: regras, aprovação remota e cadastro central
  são futuro registrado; o escopo inicial é o usuário comum (e família
  opcional), sem essa complicação.
- **Não copia arte, ícone, nome ou marca** de qualquer
  terceiro: a inspiração é a *simplicidade* e a arte será própria, no conceito visual aprovado tela por tela (D40).
- **Não é produto comercial**: é aprendizado público, para quem quiser aproveitar.

## Limitações honestas (desde já)

- Hardware suportado é o que o **FreeBSD oficial** suporta: driver que não
  existe na base não passa a existir pela nossa camada. A lista de hardware
  testado fará parte da documentação de cada release.
- A base fixada é o **FreeBSD 15.2-RELEASE**, com suporte do fabricante até
  **30/09/2027** (série 15 até **31/12/2029**): trocar a base antes do fim
  do suporte, registrado em [`versoes.md`](versoes.md), faz parte do plano
  — nunca ficar sem correção oficial em silêncio.
- Programas Linux e programas .exe/.msi dependem das camadas de compatibilidade: alguns
  funcionam bem, outros com ressalva, outros não funcionam (listas honestas,
  sempre).
- A home isolada protege os arquivos do usuário de programas curiosos ou
  comprometidos, mas **não é antivírus nem cofre absoluto**: senha fraca, arquivo
  sincronizado por engano e programa com permissão concedida continuam sendo
  responsabilidade do usuário — a interface precisa deixar isso claro sem assustar.
- **P33VOS é o codinome forte** (D41); o nome oficial elegante está em aberto e
  só fecha após escolha do criador e checagem de marca — busca limpa de
  colisão não é liberação jurídica.
- A **matriz de viabilidade** (etapa 4, seção 14) separa o que dá só com a
  nossa camada, o que dá com limite e o que não dá sem mexer na base ou sem
  o fabricante — incluindo firmware inicial (fora do nosso controle) e
  Secure Boot (limite declarado, com passo a passo, até haver caminho
  oficial pronto). A promessa vale da tela do instalador/login em diante.

## Como ler esta especificação

| Documento | O que tem dentro |
|-----------|------------------|
| [`AGENTS.md`](AGENTS.md) | Regras para qualquer agente de IA replicar o sistema sem ambiguidade: decisões fechadas, proibições, metodologia, publicação. **Comece por aqui se for construir.** |
| [`docs/etapas/etapa-01-ideia-e-objetivo.md`](docs/etapas/etapa-01-ideia-e-objetivo.md) · [`docs/etapas/etapa-02-pesquisa.md`](docs/etapas/etapa-02-pesquisa.md) · [`docs/etapas/etapa-03-requisitos.md`](docs/etapas/etapa-03-requisitos.md) | Ideia e objetivo, pesquisa com evidência e requisitos — as entradas desta especificação. |
| [`docs/etapas/etapa-04-projeto-conceitual.md`](docs/etapas/etapa-04-projeto-conceitual.md) | Centro do projeto: sumário executivo, princípios, domínio, atores, glossário, C4, casos de uso, experiência, defesa em camadas, matriz de viabilidade e rastreabilidade. |
| [`docs/etapas/etapa-05-projeto-logico.md`](docs/etapas/etapa-05-projeto-logico.md) | Módulos e interfaces (configuração, instalador, programas de fábrica, atualizador, Guardião, perfil KDE, compatibilidade Linux e programas .exe/.msi), fluxos e ADRs. |
| [`docs/etapas/etapa-06-projeto-fisico.md`](docs/etapas/etapa-06-projeto-fisico.md) | Tecnologias e versões fixadas/a fixar, estrutura de pastas completa, build da ISO sobre a base oficial, pacotes selecionados, segurança e plano de testes. |
| [`docs/etapas/etapa-07-planejamento.md`](docs/etapas/etapa-07-planejamento.md) | Entregas pequenas (MVP em diante), critérios de aceite, publicação (ISO só como asset da release, sem compactar), painel de teste e documentação completa. |
| [`docs/arquitetura/modelo-sistema-proprio.md`](docs/arquitetura/modelo-sistema-proprio.md) | **Fork suave (sistema derivado) com suporte oficial:** onde mudanças complexas moram, remendo mínimo excepcional, teste automático a cada base e contribuição ao fabricante, em fork suave, sem suporte eterno. |
| [`docs/circuitos/README.md`](docs/circuitos/README.md) | Parte dedicada de circuitos: geral, boot/login, instalador, home isolada/Guardião, sincronização, atualização, Linux, contratos/fronteiras, programas .exe/.msi e contas/segurança — diagrama, passo a passo e rastreabilidade por circuito. |
| [`docs/governanca-e-qualidade/README.md`](docs/governanca-e-qualidade/README.md) | **Super profissional e super completo:** riscos com dono/resposta, qualidade e testes com portões, segurança e privacidade, acessibilidade e idiomas, suporte e manutenção, versionamento/releases/rollback e rastreabilidade completa. |
| [`docs/manual/README.md`](docs/manual/README.md) | Manual completo para leigo: o que é, como vai ser usar, home isolada simples, o que não faz e ordem de leitura. |
| [`docs/conceito/home-isolada.md`](docs/conceito/home-isolada.md) | A home isolada em detalhe: o problema, os dois sentidos do isolamento e a sincronização escolhida pelo usuário. |
| [`assets/conceito/conceito-p33vos-v4.png`](assets/conceito/conceito-p33vos-v4.png) | Imagem conceitual atual das 4 telas, com o codinome P33VOS desenhado (aprovada pelo criador em 2026-12-31; versão anterior guardada, nunca substituída). |
| [`assets/conceito/fluxograma-completo-v1.png`](assets/conceito/fluxograma-completo-v1.png) | Fluxograma completo do sistema inteiro, do ligar ao cofre — documento em [`docs/circuitos/fluxograma-completo.md`](docs/circuitos/fluxograma-completo.md). |
| [`assets/conceito/circuito-completo-v6.png`](assets/conceito/circuito-completo-v6.png) | Diagrama atual do circuito inteiro: firmware → bootloader amigável → login → desktop → programas isolados → programas de fábrica/atualização, fork suave (sistema derivado) sobre a base oficial. |
| [`assets/conceito/bootloader-amigavel-v2.png`](assets/conceito/bootloader-amigavel-v2.png) | Bootloader amigável: logo animada silenciosa, Esc com menu simples e passagem limpa ao login; firmware como limite declarado. |
| [`CHANGELOG.md`](CHANGELOG.md) · [`LICENSE`](LICENSE) | Histórico de mudanças e licença BSD 2-Clause. |

## Acesso de teste

Existe um MVP "liga e entra" **local** (ISO de 1,4 GB, boot provado em
QEMU+OVMF), aguardando o teste do criador — guia em
[`docs/entregas/mvp-liga-e-entra/como-testar.md`](docs/entregas/mvp-liga-e-entra/como-testar.md).
Ainda **não há release pública**: ISO só vira asset de release, sem
compactar, com SHA256 e guia, depois do teste e do "pode" do criador.
Senha de demonstração, quando houver em imagem de teste, é só para testar:
nunca é a senha de uma instalação real, que o usuário define no instalador.

## Regras do projeto em resumo

Metodologia de 12 etapas sem pular sem registrar o porquê; aprovação do
criador antes de executar coisa nova e antes de publicar; artes nunca são
substituídas (arquivo novo, nome novo, link no README); nome do criador só
onde ele autorizar (nos documentos públicos, apenas "o criador"); trabalho em
pastas locais com Git/terminal, evitando navegador; ISO só como asset da
release, sem compactar; e sincronização permanente com o repositório
principal do P33V3S quando uma mudança afetar os padrões de todos os projetos.
O texto completo e sem ambiguidade está no [`AGENTS.md`](AGENTS.md).

## Atualização automática total e Debian já na instalação (D42/RF-80)

**Atualização automática total e Debian já na instalação (D42/RF-80):** tudo atualiza **sozinho, sem senha, sem forçar e sem a pessoa precisar ver ou clicar** — **base FreeBSD oficial**, **programas oficiais instalados** e **VM Debian** — em **ciclos separados**, só de origem oficial verificada, com **ponto de volta** antes, teste e **falha voltando sozinha** com aviso simples depois. Quem executa é serviço do sistema com poder estreito e registrado, nunca programa de fora nem elevação aberta; reinício nunca é forçado no meio do trabalho — quando a troca exigir boot, ela é preparada e confirmada na próxima entrada natural. A **VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica**, para o primeiro `.deb` não esperar baixar; o incremento inicial é enxuto (cerca de 220–330 MiB de referência, D45) e medido por entrega. Se a Debian instalada estiver atrás de correção crítica, ela atualiza automaticamente em segundo plano e uso novo inseguro é barrado com frase simples até ficar segura.

```mermaid
flowchart TB
    S["Serviço do sistema<br/>sem senha nem clique"] --> B["Base FreeBSD oficial<br/>pkgbase + ponto de volta"]
    S --> P["Programas oficiais instalados<br/>mesmo pkg"]
    S --> D["VM Debian já instalada<br/>ciclo próprio"]
    B --> T{"Teste verde?"}
    P --> T
    D --> T
    T -->|"sim"| OK["Confirma sozinho"]
    T -->|"não"| V["Volta atrás sozinho<br/>aviso simples depois"]
```

## Ícone discreto de atualização (D43/RF-81)

**Ícone discreto de atualização (D43/RF-81):** durante a atualização automática (D42), aparece **um único ícone ao lado do relógio** na barra, para a pessoa saber que eventual lentidão de rede ou desempenho vem da atualização — sem precisar abrir nada nem fazer nada. Ao começar, um **aviso rápido de poucos segundos** surge na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco**, sem botão obrigatório e sem interromper o trabalho; ele some sozinho. O ícone fica só enquanto atualiza e **desaparece ao terminar**; clicar nele é opcional e mostra só frase simples do estado, nunca palavra técnica, senha ou pedido de ação. Falha continua avisada depois, em frase simples, sem travar o uso (D42). Nada de janela no meio da tela, som ou insistência: ciência discreta, trabalho intacto.

```mermaid
flowchart LR
    A["Atualização automática<br/>começou (D42)"] --> I["Ícone ao lado<br/>do relógio"]
    A --> P["Aviso de poucos segundos<br/>parte inferior, escondido"]
    P --> S["Some sozinho<br/>sem roubar foco"]
    I --> T{"Terminou?"}
    T -->|"não"| I
    T -->|"sim"| F["Ícone desaparece<br/>trabalho intacto"]
```

## Ícone discreto também na atualização da VM Debian (D44/RF-82)

**Ícone discreto também na atualização da VM Debian (D44/RF-82):** o sistema sabe, por trás, quando a **VM Debian** precisa atualizar — nova versão, correção comum ou crítica e fim de suporte — e **acompanha o andamento** da atualização automática dela (D42) sem a pessoa precisar ver, clicar ou pôr senha. Para a pessoa, é **o mesmo sinal único** de qualquer atualização: **um único ícone ao lado do relógio** enquanto atualiza e **aviso rápido de poucos segundos** na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco** nem interromper o trabalho; o ícone **desaparece ao terminar**. Nunca ícone separado, palavra técnica, nome de máquina virtual, senha ou pedido de ação: a pessoa só sabe que eventual lentidão de rede ou desempenho vem de uma atualização. Falha ou reconstrução volta atrás sozinha e avisa depois em frase simples, sem travar o uso.

```mermaid
flowchart LR
    M7["M7 — Linux invisível<br/>sabe que a VM Debian<br/>precisa atualizar"] --> M4["M4 — Atualizador<br/>acompanha o andamento<br/>por trás"]
    M4 --> M6["M6 — Perfil KDE<br/>mesmo sinal único"]
    M6 --> I["Um único ícone<br/>ao lado do relógio"]
    M6 --> A["Aviso de poucos segundos<br/>parte inferior, escondido"]
    I --> T{"Terminou?"}
    T -->|"não"| I
    T -->|"sim"| F["Ícone desaparece<br/>trabalho intacto"]
```

## Debian enxuto na instalação, funcional e completo (D45/RF-83)

**Debian enxuto na instalação, funcional e completo (D45/RF-83):** a VM Debian já vem junto na instalação (D42), mas **não é a ISO instaladora gigante do Debian** — é uma **base Debian mínima oficial, sem desktop**, já instalada e compactada. “Completo” significa base oficial com kernel, rede, segurança, `apt/dpkg` e acesso a todo o repositório Debian; **não** significa tudo pré-instalado. Referência medida na listagem das imagens cloud oficiais do Debian 13 amd64 datada de 2026-12-17: `genericcloud` em **217,88 MiB** (`tar.xz`) e `generic` em **307,40 MiB** (`tar.xz`) — ou seja, incremento inicial realista de **cerca de 220–330 MiB** na mídia, antes de otimização própria, sempre medido e publicado por entrega, nunca prometido de cabeça. A variante `generic` é o ponto de partida seguro por compatibilidade; `genericcloud`, menor, só entra se bootar e passar nos testes no bhyve. A base nasce **compartilhada e somente leitura** para todos os contêineres `.deb`, transportada compactada (por exemplo `tar.xz`, SquashFS ou EROFS, a provar na etapa física) e instalada em **disco virtual esparso sobre ZFS comprimido** (LZ4 por desempenho; zstd baixo/médio só se espaço mandar e o custo for medido): a VM enxerga espaço confortável, mas o disco só ocupa o que foi gravado. Cada programa guarda só a camada dele; **dependências entram sob demanda**, uma vez só e compartilhadas, da fonte oficial Debian, sem recomendações por padrão e com exceções testadas por programa quando uma recomendação for necessária à função. Cache de pacotes, logs e temporários são limpos automaticamente, descarte/`fstrim` periódico devolve blocos ao ZFS, pontos de volta de atualização expiram depois da prova e desinstalar devolve o espaço do contêiner. **Deduplicação ZFS não é padrão**: base compartilhada, clones e snapshots resolvem sem cobrar RAM/CPU da deduplicação. Limites honestos: programa pesado continua ocupando o espaço real das bibliotecas dele; dependência ainda não incluída precisa de internet na primeira instalação; incluir de fábrica um conjunto comum de bibliotecas gráficas/multimídia reduz esse risco ao preço de mídia um pouco maior; espaço inicial pequeno não garante espaço final — uso real é medido, limpo sozinho no que for seguro e mostrado em linguagem simples, com detalhe para suporte. Fontes conferidas em 2026-12-31: [listagem das imagens cloud do Debian 13](https://mirrors.ustc.edu.cn/debian-cdimage/cloud/trixie/latest), [wiki oficial de imagens cloud do Debian](https://wiki.debian.org/Cloud), [listagem oficial da mídia de instalação](https://cdimage.debian.org/mirror/cdimage/release/current/amd64/iso-cd/), [manual do apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) e [compressão no OpenZFS](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Data%20Storage/Compression.html). Nada implementado ainda.

```mermaid
flowchart TB
    M["Mídia de instalação<br/>base Debian mínima compactada<br/>cerca de 220–330 MiB de referência"] --> B["Base Debian compartilhada<br/>somente leitura, sem desktop"]
    B --> Z["Disco virtual esparso<br/>ZFS comprimido"]
    Z --> C1["Contêiner do programa A<br/>só a camada dele"]
    Z --> C2["Contêiner do programa B<br/>só a camada dele"]
    D["Dependência que falta"] -->|"sob demanda, uma vez só<br/>fonte oficial Debian"| B
    C1 -->|"desinstalar"| L["Espaço devolvido<br/>cache limpo"]
    C2 -->|"desinstalar"| L
```

## Cinco decisões da home isolada fechadas (D46/RF-84)

**Cinco decisões da home isolada fechadas (D46/RF-84):** aprovado pelo criador em 2027-01-01, fechando as cinco decisões que estavam em aberto na home isolada. **1) Arrependimento de 30 dias:** ao fechar um programa sem guardar nada no cofre, a caixa temporária fica **lacrada por 30 dias** para arrependimento — reaberta só pelo Guardião, só para a pessoa escolher o que sincronizar — e depois é destruída de vez, liberando o espaço. **2) Privilégios por programa, como em celular:** na primeira vez que o programa usa um privilégio, o sistema pergunta em linguagem simples se aceita; o básico (rede e som) nasce liberado por padrão, e o sensível (microfone, câmera, área de transferência, pendrive e impressão) só passa com permissão da pessoa na hora, revogáveis, podendo dar e tirar privilégios depois, por programa e por conta. A identificação é **pelo uso real**: a tentativa é barrada antes de passar e o pedido aparece na primeira tentativa, pois programa de fora nem sempre declara tudo antes — nada passa em silêncio. **3) Limite de espaço flexível:** a caixa cresce conforme o programa precisa, sem teto fixo que quebre programa legítimo; se crescer demais, o sistema avisa em linguagem simples e a pessoa pode apertar ou soltar o limite por programa, sem apagar arquivo antigo por conta própria. **4) Pontos de volta de 30 dias:** a home permanente guarda pontos de volta dos **últimos 30 dias**; os mais antigos expiram sozinhos para não encher o disco, e voltar no tempo é só dentro daquela caixa, sem tocar no cofre nem no resto. **5) Programa que não funciona isolado:** primeiro ganha **home isolada permanente, por tempo indefinido** — mesma casa sempre, configurações e arquivos lá dentro, continuando sem enxergar o cofre nem o sistema; se nem assim funcionar, o sistema avisa em linguagem simples que será necessário usar **sem isolamento**, explica o risco e só instala assim com **permissão expressa** da pessoa, com **cancelar visível**, registro e ponto de volta — nunca em silêncio, nunca como plano B automático do Guardião. Detalhe: `docs/conceito/home-isolada.md` §11.4, circuitos 03/04, RF-84/RI-42/CU-26, ADR-024, risco R-25. Nada implementado ainda.

```mermaid
flowchart TD
    A[Programa abre na caixa isolada] --> B{Precisa de privilégio sensível?}
    B -->|primeira vez| C[Sistema pergunta em linguagem simples]
    C -->|aceita| D[Privilégio vale só para este programa]
    C -->|nega| E[Continua sem o privilégio]
    B -->|básico: rede e som| D
    A --> F{Funciona isolado?}
    F -->|temporária não| G[Home permanente por tempo indefinido]
    G -->|nem assim| H[Aviso simples: uso sem isolamento]
    H -->|permissão expressa| I[Instala sem isolamento, registrado]
    H -->|cancelar| J[Não instala]
    A --> K[Fecha sem guardar: caixa lacrada 30 dias]
    G --> L[Pontos de volta dos últimos 30 dias]
```

Em uma frase: arrependimento e pontos de volta de 30 dias, privilégios perguntados na primeira vez e revogáveis, espaço flexível com aviso, e sem isolamento só com aviso e permissão expressa.

## Pontos de volta pontuais, só em mudanças reais (D47/RF-85)

**Pontos de volta pontuais, só em mudanças reais (D47/RF-85):** aprovado pelo criador em 2027-01-01. Ponto de volta **não nasce por calendário nem por ligar o computador**: ele é criado **pontualmente, só antes de mudança real** no sistema ou na home — atualização da base/programas/Debian, instalação, desinstalação ou atualização de programa, mudança importante de configuração, sincronização relevante para o cofre, instalação sem isolamento e porta do especialista. Ligar, desligar, entrar na conta, abrir/fechar programa sem mudança relevante e passar o dia **não criam ponto novo**, para economizar espaço. Se nada mudou desde o último ponto, nenhum ponto duplicado é criado. A **retenção continua de 30 dias** (D46): pontos de mudanças reais dos últimos 30 dias ficam guardados e os mais antigos expiram sozinhos, liberando o espaço; voltar no tempo é só dentro do sistema/home afetado, sem tocar no cofre. Detalhe: circuitos 03/05, fluxograma completo, RF-85/RI-43/CU-27, ADR-025, risco R-26. Nada implementado ainda.

```mermaid
flowchart TD
    A[Ligou o computador / entrou na conta] --> B{Houve mudança real?}
    B -->|não: só ligou, abriu ou fechou| C[Nenhum ponto novo<br/>espaço economizado]
    B -->|sim: atualização, instalação,<br/>configuração, sincronização relevante| D[Cria ponto de volta<br/>antes da mudança]
    D --> E[Mudança acontece e é provada]
    E --> F[Ponto guardado por 30 dias]
    F --> G[Mais de 30 dias: expira sozinho<br/>e libera o espaço]
```

Em uma frase: ponto de volta só em mudança real, nunca por ligar o computador, guardado por 30 dias.
