# Etapa 6 — Projeto físico

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** as tecnologias, pastas e caminhos concretos que transformam o desenho em sistema.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Governança e qualidade (D22/RF-66):** riscos, testes/portões, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção, versionamento/releases/rollback e rastreabilidade completa em [`docs/governanca-e-qualidade/`](../governanca-e-qualidade/README.md) — padrão de grande empresa, nada inventado, limite honesto declarado.

> Metodologia P33V3S, etapa 6 de 12. Entradas: conceito
> ([etapa 4](etapa-04-projeto-conceitual.md)) e desenho lógico
> ([etapa 5](etapa-05-projeto-logico.md): módulos M1–M8, contratos, ADRs).
> Saída: tecnologias e versões a fixar, estrutura de pastas completa, build
> da ISO, pacotes selecionados, segurança e plano de testes — o desenho que a
> implementação (etapa 8) executa depois do "pode" do criador (etapa 7).

> **Honestidade de estado:** documento completo para leitura do criador
> (2026-12-28). A base já foi fixada e provada no MVP local
> (FreeBSD 15.2-RELEASE, ver `versoes.md`); o resto continua especificação.
> Onde está "a fixar", o valor exato é escolhido na entrega correspondente,
> com evidência (fonte oficial) — nunca chutado. **Nenhuma implementação
> nova antes de estar tudo redondo e aprovado pelo criador.**

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](../circuitos/02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](../circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](../circuitos/06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](../circuitos/08-compatibilidade.md) |


## 1. Tecnologias e versões a fixar

Regra geral: **versão fixada por escrito, com fonte oficial e data da
escolha**, num único arquivo vivo (`versoes.md` na raiz do projeto, criado na
primeira entrega). Atualizar versão é mudança registrada (CHANGELOG), testada
e com volta atrás — nunca "pega a mais nova e torce".

| Peça | Escolha | Versão |
|------|---------|--------|
| Base | FreeBSD oficial, ramo estável de produção (release), arquitetura x86-64 (amd64) primeiro; instalada/atualizada por **pkgbase** (método recomendado do fabricante; `freebsd-update` só transição — D-22/RF-67) | **Fixada: 15.2-RELEASE amd64** em `versoes.md`, fonte oficial e SHA256 conferidos no MVP; suporte até **30/09/2027**, série 15 até **31/12/2029** |
| Boot | Bootloader oficial da base + tela de boot silenciosa por configuração oficial (M1); Esc alterna detalhes | A da base fixada; alteração só pela exceção mínima inventariada de D-23 |
| Mudanças complexas próprias | Camada **M1 — Configuração** a **M8 — Compatibilidade isolada**, módulos separados nas portas oficiais e contribuição ao fabricante; remendo mínimo isolado só quando inevitável (D-23) | Inventário por release; módulo/remendo recompilado e testado a cada base |
| Desktop | KDE Plasma pelos pacotes oficiais da base + perfil nosso (M6), **sessão Wayland exclusiva** (D-22/RF-68) | **Plasma 6.8.4** nos ports desde 01/12/2026; registrada em `versoes.md` |
| Login gráfico | **SDDM sob KWin Wayland** (pacotes oficiais), com tema nosso; nunca sessão X11 | Idem |
| Programas X11 antigos / Wine (M8) | X11 antigo via **Xwayland**; Wine em **Wayland direto por padrão**, com **Xwayland automático só se o programa exigir**, detecção na primeira abertura, escolha no contêiner e reteste após atualizar o Wine; teste próprio na lista honesta (tela/GPU/captura) | Provado na entrega do M8; item fora da lista não é anunciado |
| Pacotes/programas | Canais oficiais de pacotes da base — **o mesmo `pkg` da base (pkgbase) e dos programas** (programas de fábrica M3 e atualizador M4 sobre eles; sem loja, D-29; ponto de volta ZFS antes de atualizar) | Conjunto registrado por entrega (lista de pacotes versionada) |
| Compatibilidade .exe/.msi | **compatibilidade isolada** (M8) configurado de fábrica, contêiner isolado por aplicação, lista honesta; VM de sistema proprietário de terceiro só com licença do usuário, **nunca distribuir material de fabricante de terceiro** | Versão do Wine fixada em `versoes.md` na entrega; lista honesta provada nessa versão |
| Compatibilidade Linux | **VM invisível** (M7) com base **Debian mínima** compartilhada dormindo e contêiner isolado por aplicação; Linuxulator oficial como caminho leve complementar. **Leveza (D-17/RNF-15):** base já na instalação, pronta de fábrica (ISO maior, medido), compartilhada, dormindo e liberando memória, compressão e base compartilhada (sem deduplicação padrão, D45), limpeza automática, desinstalar devolve o espaço; medições disco/memória por release | Versão da base fixada em `versoes.md` na entrega; lista honesta provada nessa versão |
| Contas e elevação | Conta única comum criada pelo instalador (M2), política declarativa no M1 e janela de elevação do M6 sobre mecanismos oficiais de contas/permissões da base; `root` trancado sem login direto; família opcional com cofres separados; empresa futuro registrado (D-18) | Mecanismo oficial da base fixada; prova RF-59…RF-63 na entrega correspondente |
| Isolamento da home | Mecanismo oficial da base a escolher entre os candidatos avaliados na entrega do Guardião (ex.: jail, Capsicum, permissões/usuários dedicados — decisão registrada em ADR novo, com prova) | A da base fixada |
| Instalador (M2), programas de fábrica (M3), atualizador (M4), Guardião (M5) | Programas nossos, linguagem a fixar na entrega de cada um (critério: simples de manter, didático no código, boa integração com KDE) | Versão do próprio projeto (SemVer) |
| Build da ISO | Ferramenta oficial de geração de imagem da base + nossos arquivos de camada embutidos (seção 3) | A da base fixada |
| Teste da ISO | Painel de teste rodando a ISO de verdade (virtualização) + máquina real do criador quando ele decidir | Registrado por entrega |

Critérios de fixação (valem para toda linha): fonte oficial, versão estável
(nunca ramo de desenvolvimento para o usuário), hash/assinatura conferidos
quando a fonte oferece, e registro em `versoes.md` com data e motivo.

```mermaid
flowchart TB
    subgraph camada["Nossa camada M1–M8"]
        M1["M1 Configuração e contas"] --> M6["M6 KDE Wayland e elevação"]
        M2["M2 Instalador · pkgbase"] --> M1
        M3["M3 Programas opcional"] --> M5["M5 Guardião"]
        M4["M4 Atualizador · pkgbase"] --> M1
        M7["M7 Linux invisível"] --> M5
        M8["M8 compatibilidade isolada · Wayland direto<br/>Xwayland automático se exigir"] --> M5
    end
    camada --> B["Base FreeBSD oficial"]
    camada --> MOD["Módulos separados<br/>portas oficiais"] --> B
    M5 --> H[("Home oficial — cofre")]
```

## 2. Estrutura de pastas completa

Raiz limpa, código por módulo, documentação por tipo, README espelhando as
pastas e README em cada pasta principal. Cada pasta e arquivo entram no
**mapa completo do projeto** (documentação, seção 6) com: o que é, para que
serve, quem gera e se pode editar à mão.

```text
p33vos/
├── README.md · LICENSE · AGENTS.md · CHANGELOG.md · versoes.md
├── docs/
│   ├── etapas/        # etapas 1 a 7 da metodologia
│   ├── conceito/      # home isolada em detalhe
│   ├── arquitetura/   # circuitos lógicos (Mermaid)
│   ├── manual/        # manual completo para leigo
│   ├── entregas/      # prova e guia de cada entrega (MVP…)
│   └── mapa-do-projeto.md  # cada pasta/arquivo, gerado por script
├── src/               # código da camada por módulo
│   ├── m1-configuracao/  # ajustes declarativos (camada/)
│   ├── m2-instalador/ · m3-programas/ · m4-atualizador/
│   ├── m5-guardiao/ · m6-perfil-kde/ · m7-linux/
├── assets/conceito/   # artes próprias (nunca substituir: arquivo novo)
├── scripts/           # build da ISO e conferências, comentados
├── tests/             # unitários/integração/e2e da nossa camada
└── .github/           # comunidade, segurança e CI
```

Regras da árvore: nada de ISO dentro do repositório (ISO é asset de release);
nada de duplicado tipo `v1`/`v1.1` de documento (arquivo vivo único; artes são
a exceção, sempre arquivo novo); arquivo gerado por script é marcado como
gerado no mapa do projeto e nunca editado à mão.

## 3. Build da ISO sem virar fork da base

O build monta a imagem em camadas, e a prova de inventário da base em fork suave faz
parte do próprio build:

1. **Obter a base oficial** na versão fixada, da fonte oficial, conferindo o
   hash/assinatura oficial. Sem fonte oficial e hash conferido, o build para.
2. **Padrão: não recompilar nem remendar a base.** Kernel e bootloader entram
   como entregues. Exceção só remendo mínimo isolado inevitável de D-23,
   separado, inventariado e reaplicado/testado; remendo espalhado para e reporta.
3. **Embutir a nossa camada**: arquivos de `src/m1-configuracao/camada/` (M1), perfil
   `src/m6-perfil-kde/` (M6), compatibilidade `src/m7-linux/` (M7) e `src/m8-compatibilidade/` (M8),
   programas nossos (M2–M5), lista de pacotes selecionados e artes
   (`assets/`), nos lugares oficiais que a base prevê para configuração e
   programas.
4. **Gerar a ISO** com a ferramenta oficial de imagem da base, bootável em
   UEFI, caindo no instalador gráfico (M2) — e, no modo de teste/ao vivo que
   a entrega definir, direto no login/desktop para o criador experimentar.
5. **Provar a fronteira da base**: inventariar base, camada, módulos e
   remendos; hash oficial é a regra e qualquer divergência é exatamente a
   inventariada, com teste e plano de saída. Resultado no relatório.
6. **Gerar o SHA256 da ISO** e o guia de teste da entrega. A ISO sai **sem
   compactar**, só como asset da release com tag, depois do teste e do "pode"
   do criador (etapa 7). Nunca dentro do repositório.

O script de build mora em `scripts/`, é comentado didaticamente em português
(intuito, ordem e o que quebra se faltar um passo) e falha alto e claro se
qualquer conferência não bater — nunca gera ISO "mais ou menos".

```mermaid
sequenceDiagram
    participant B as Build
    participant F as Fonte oficial FreeBSD
    participant I as ISO P33VOS
    B->>F: baixa base fixada e confere hash
    B->>I: embute só a nossa camada
    B->>I: inventaria base, camada, módulos e remendos
    B-->>I: SHA256 e guia de teste
```

## 4. Pacotes selecionados (a lista curta, justificada)

Critério: cada programa pré-instalado responde "para que o usuário comum
precisa disso no dia a dia?" em uma frase. Sem resposta, não entra — e
**não há loja** para o resto (D-29): quem quiser mais baixa da fonte
oficial e instala por dois cliques, isolado. A lista viva e justificada item a item é
lista viva versionada junto do projeto; o desenho inicial é:

| Categoria | O que entra (um por função) | Por quê |
|-----------|-----------------------------|---------|
| Desktop | KDE Plasma 6.8.4 (sessão Wayland) + perfil nosso (M6); SDDM sob KWin Wayland | O desktop limpo do conceito, na única sessão que o pacote oficial entrega |
| Arquivos | Gerenciador de arquivos do KDE | Dois cliques, pastas, pendrive |
| Navegador | Um navegador web dos pacotes oficiais | A função nº 1 do dia a dia |
| Documentos | Suíte de escritório dos pacotes oficiais | Abrir/editar documento e planilha |
| Mídia | Um reprodutor de áudio/vídeo e um visualizador de imagens/PDF | Foto, vídeo e PDF sem instalar nada |
| Programas/atualização | M3 (seleção) + M4 nossos | Fábrica dos pacotes oficiais; atualizar tudo automaticamente, sem senha; sem loja |
| Proteção | M5 Guardião (home isolada) | A fronteira dos programas |
| Compatibilidade | M7 Linux + M8 compatibilidade isolada configurados | Programa Linux ou .exe/.msi pronto para usar, sem ver a engrenagem |
| Utilidades mínimas | Editor de texto simples, calculadora, captura de tela, descompactador | O básico que todo mundo procura |

Fora da lista inicial, de propósito: ferramentas de desenvolvimento, servidores,
segundo navegador, suítes duplicadas e qualquer "pode ser útil um dia". Quem
quiser, baixa da fonte oficial e instala por dois cliques — já isolado pelo Guardião.

## 5. Segurança

- **Base oficial e canais oficiais**: atualização da base e dos pacotes só
  pelos canais oficiais — base e programas pelo mesmo `pkg` (**pkgbase**,
  caminho principal; `freebsd-update` só transição registrada), com **ponto
  de volta ZFS antes**; hash/assinatura conferidos no build e na atualização.
- **Correção oficial sem atraso (D-23):** base nova + camada + módulos +
  remendos ainda justificados passam em teste automático; publicar só verde.
  Peça nossa incompatível é corrigida/desligada/removida, nunca segura a
  correção de segurança.
- **Sessão gráfica Wayland**: login SDDM sob KWin Wayland e desktop Plasma
  6.8 em sessão Wayland; programa X11 antigo via Xwayland e Wine em Wayland direto/Xwayland automático provados na lista
  honesta (tela/GPU/captura) — nunca prometer sessão X11 (RI-27).
- **Contas — usuário comum primeiro (D-18):** uma conta só criada na
  instalação, **comum no dia a dia**; ação administrativa pede a senha
  definida na instalação em janela do sistema com **frase simples**, libera
  **só aquela ação** e o poder acaba ao terminar. **`root` trancado, sem
  login direto** no uso normal; recuperação guiada e registrada, nunca
  entrar como chefe. **Programa isolado sem poder admin**, sem desenhar
  pedido de senha nem pedir elevação. **Família opcional** com
  contas/cofres separados, só a designada eleva. **Empresa** (regras,
  aprovação remota, cadastro central, suporte registrado) é **futuro
  registrado**, fora do escopo inicial. Circuito:
  [`docs/circuitos/09-contas-e-seguranca.md`](../circuitos/09-contas-e-seguranca.md).
- **Home isolada como padrão**: todo programa — nativo ou Linux — nasce com
  pasta isolada; nenhum nasce enxergando a home real (ADR-004). Exceção, se um
  dia existir, é decisão registrada e aprovada, nunca atalho silencioso.
- **Cópia da estrutura sem o sensível** (ajuste de 27/12/2026): no nascimento,
  o Guardião povoa a pasta isolada com a estrutura da home real (pastas,
  configurações comuns, fontes, tema, idioma) filtrada pela **lista de
  sensíveis** — documentos, fotos, senhas, chaves, histórico e arquivos
  pessoais nunca copiam por padrão. A lista é dado de configuração da camada
  (M1/M5), segura de fábrica ("na dúvida, não copia"), ajustável pelo
  usuário com registro e valendo só para nascimentos seguintes. A cópia é
  arquivo comum copiado pelo Guardião sobre os mecanismos oficiais da etapa
  5/conceito (dataset próprio por caixa, snapshot de nascimento para
  inventariar o que mudou) — nunca montagem, link ou espelho da home real,
  e escrita do programa fica na cópia até a sincronização aprovada.
- **Senha é do usuário**: definida por ele no instalador; nunca senha padrão
  em instalação real. Senha de demonstração só em imagem de teste, declarada
  como demonstração no README e na tela.
- **Sem segredo no repositório**: credencial, chave e dado pessoal fora do
  código e dos documentos; conferência de vazamento antes de publicar.
- **Privacidade por padrão**: nada de telemetria escondida; qualquer coleta
  futura é decisão explícita do criador, declarada em linguagem simples.
- **Honestidade de limite**: home isolada reduz estrago, não é antivírus;
  compatibilidade Linux tem lista honesta; hardware suportado é o da base.
  Limite declarado é parte da segurança, não fraqueza do marketing.

## 6. Documentação física (onde cada coisa mora)

Manual completo para leigo em [`docs/manual/`](../manual/README.md) (o que
é, como vai ser usar, home isolada simples, o que não faz, ordem de
leitura; cresce com cada entrega: compilar, ISO testável, glossário,
problemas comuns); README da raiz com todas as telas em
captura real, acesso de teste quando houver, o que faz/não faz, limitações e
apontamentos; mapa completo de pastas/arquivos com cobertura conferida;
README em cada pasta principal; código comentado didaticamente em português;
diagramas Mermaid/C4 versionados com o código; ADRs na etapa 5;
CHANGELOG a cada release. Regras completas no [`AGENTS.md`](../../AGENTS.md),
seção 6.

## 7. Plano de testes

Pirâmide de testes sobre **a nossa camada** (a base oficial é testada pelo
fabricante; nós provamos que não a quebramos e que a experiência funciona),
com rastreabilidade requisito → teste e CI verde antes de qualquer merge:

| Nível | O que prova | Exemplos |
|-------|-------------|----------|
| **Unitários** (`tests/unitarios/`) | Peças nossas isoladas | Regras do Guardião (o que pode atravessar), filtro da lista de sensíveis na cópia da estrutura (sensível marcado nunca copia; estrutura copia), leitura da lista honesta na instalação por dois cliques, idempotência da camada |
| **Integração** (`tests/integracao/`) | Módulos conversando pelos contratos da etapa 5 | Dois cliques instala → Guardião cria pasta isolada; atualizador cria ponto de volta ZFS, atualiza pelo pkgbase e volta atrás; login SDDM sob KWin Wayland e programa X11 antigo via Xwayland; Wine em Wayland direto por padrão, com Xwayland automático só se o programa exigir |
| **E2E na ISO** (`tests/e2e/`) | O circuito inteiro, como o usuário vive | Sobe a ISO: boot silencioso → Esc mostra detalhes → login na conta única comum (SDDM sob KWin Wayland) → desktop limpo em sessão Wayland → dois cliques abre programa isolado sem admin → sincroniza arquivo → dois cliques instala programa da fonte oficial isolado → ação admin pede senha com frase simples e o poder acaba → atualiza pelo pkgbase com ponto de volta ZFS → programa .exe/.msi de teste abre em Wayland direto por padrão, com Xwayland automático se exigir (tela/GPU/captura conferidos); login direto como root recusado |
| **Conferências de build** | Fronteira da base e artefato íntegro | Inventário base/camada/módulos/remendos; hash oficial como regra; SHA256 da ISO; links e mapa conferidos |
| **Troca de base** | Atualização oficial do fork suave | Base nova + peças reaplicadas; boot/circuitos/regressão automáticos; verde publica, vermelho bloqueia (RF-70) |
| **Teste do criador** | A experiência real, no painel e/ou na máquina dele | Abrir, ver, parar, reiniciar o painel; instalar e usar; só publica com o "pode" dele |

Critérios de passagem: CI verde, e2e do circuito completo verde, captura real
comparada com a imagem conceitual (visual idêntico ao conceito, sem texto
cortado nem arte serrilhada) e lista honesta atualizada com o que foi provado
na versão da entrega. Teste que falha não é "quase": ou corrige, ou a entrega
não publica, com rollback para a última tag boa se algo já tiver ido ao ar.

> **Plano em partes (2026-12-28):** instalador nosso sobre ferramentas
> oficiais → bootloader amigável sobre o oficial → kernel configurado/módulos separados,
> base completa e oficial, sem suporte nosso à base — detalhe na
> [etapa 7, seção 2.1](etapa-07-planejamento.md).

## 8. O que esta etapa entrega para a próxima

- Base fixada com evidência (`versoes.md`) e demais versões **a fixar**
  na entrega correspondente (seção 1), sem fingir prova que não existe.
- Árvore de pastas completa (seção 2) e build da ISO que prova a fronteira
  da base em fork suave (seção 3).
- Critério e desenho inicial dos programas selecionados (seção 4).
- Regras de segurança (seção 5), moradia da documentação (seção 6) e plano de
  testes com rastreabilidade (seção 7) — insumos diretos das entregas e dos
  critérios de aceite da etapa 7.

Bootloader amigável (D-24): arquivos de configuração/tema em
**M1 — Configuração**, peça separada versionada somente se necessária,
teste automático de boot/Esc/menu/voltar versão/login a cada base nova e
captura real comparada à arte `bootloader-amigavel-v2.png`.

Base Linux: imagens oficiais verificadas por assinatura/hash, inventário de versão/suporte, monitoramento de correções, reconstrução com snapshot/ponto de volta, migração de contêineres e teste antes da troca (D-25/RF-72).

Defesa em camadas (D30/RF-74) no físico: mecanismos oficiais de isolamento, base lacrada, snapshots/ponto de volta limpo, remoção inteira do contêiner e atualização oficial rápida; prova com programa malicioso simulado. Não é antivírus; impossível absoluto não existe.

Porta do especialista (D38/RF-77) no físico: base/casca lacrada por mecanismos oficiais de somente leitura e menor poder; caminho comum sem escrita na base; caminho especialista técnico e deliberado atrás da mensagem clara do sistema, com registro, ponto de volta ZFS antes e prova de que programa de teste não dispara a porta sozinho e de que cancelar não altera nada.

## ZFS resiliente no físico (D39/RF-78)

**ZFS resiliente como grande diferencial (D39/RF-78):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.

Configuração física prevista: root-on-ZFS oficial, datasets separados para base/casca, cofre, caixas e pontos de volta; compressão leve; cache limitado de forma inteligente para não roubar memória dos programas; verificação profunda agendada em ociosidade e interrompível; retenção de pontos de volta com limite de espaço e limpeza segura. Prova física: desligamento brusco repetido, corrupção induzida, volta ao ponto limpo e medições publicadas.
```mermaid
flowchart LR
    G["Gravar"] --> N["Novo estado<br/>sem sobrescrever o bom"]
    N --> C{"Completou<br/>e conferiu?"}
    C -->|"sim"| A["Estado íntegro atual"]
    C -->|"energia caiu"| U["Último estado<br/>íntegro confirmado"]
    A --> P["Ponto de volta<br/>antes de risco"]
    P --> V["Voltar sem<br/>perder o cofre"]
```

## Ambiente gráfico único e original no físico (D40/RF-79)

**Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).
Físico previsto: pacotes oficiais do KDE Plasma/SDDM/KWin Wayland fixados em `versoes.md`; tema e ícones nossos como arquivos versionados em `src/m6-perfil-kde/` (arte nova = arquivo novo, nunca substituir); fontes com licença livre registrada; animações leves, sem custo perceptível de desempenho, medido por entrega.
```mermaid
flowchart LR
    C["Conceito visual<br/>tela por tela"] --> A{"Criador<br/>aprovou?"}
    A -->|"não"| C
    A -->|"sim"| T["Tema nosso sobre<br/>KDE oficial Wayland"]
    T --> R["Captura real<br/>comparada ao conceito"]
    R --> P{"Veredito do<br/>criador?"}
    P -->|"ajustar"| C
    P -->|"publicar"| F["Entrega com<br/>identidade própria"]
```

## Atualização automática e Debian na mídia, no físico (D42/RF-80)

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
