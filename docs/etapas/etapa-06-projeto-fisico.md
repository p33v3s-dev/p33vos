# Etapa 6 — Projeto físico

> Metodologia P33V3S, etapa 6 de 12. Entradas: conceito
> ([etapa 4](etapa-04-projeto-conceitual.md)) e desenho lógico
> ([etapa 5](etapa-05-projeto-logico.md): módulos M1–M7, contratos, ADRs).
> Saída: tecnologias e versões a fixar, estrutura de pastas completa, build
> da ISO, pacotes selecionados, segurança e plano de testes — o desenho que a
> implementação (etapa 8) executa depois do "pode" do criador (etapa 7).

> **Honestidade de estado:** esta etapa é especificação. Nenhuma versão foi
> baixada, compilada ou testada ainda. Onde está "a fixar", o valor exato é
> escolhido e registrado na primeira entrega, com evidência (fonte oficial) —
> nunca chutado aqui como se já estivesse provado.

## 1. Tecnologias e versões a fixar

Regra geral: **versão fixada por escrito, com fonte oficial e data da
escolha**, num único arquivo vivo (`versoes.md` na raiz do projeto, criado na
primeira entrega). Atualizar versão é mudança registrada (CHANGELOG), testada
e com volta atrás — nunca "pega a mais nova e torce".

| Peça | Escolha | Versão |
|------|---------|--------|
| Base | FreeBSD oficial, ramo estável de produção (release), arquitetura x86-64 (amd64) primeiro | **A fixar** na entrega 1: a release estável vigente, citada pela página oficial, com hash oficial conferido |
| Boot | Bootloader oficial da base + tela de boot silenciosa por configuração oficial (M1); Esc alterna detalhes | A da base fixada; nenhuma alteração de binário |
| Desktop | KDE Plasma pelos pacotes oficiais da base + perfil nosso (M6) | A que a base fixada entrega; registrada em `versoes.md` |
| Login gráfico | O gerenciador de login que acompanha o KDE nos pacotes oficiais, com tema nosso | Idem |
| Pacotes/programas | Canais oficiais de pacotes da base (loja M3 e atualizador M4 sobre eles) | Conjunto registrado por entrega (lista de pacotes versionada) |
| Compatibilidade Linux | Linuxulator nativo da base, ativado/configurado pela camada (M7) + conjunto Linux oficial que a base recomenda | A da base fixada; lista honesta provada nessa versão |
| Isolamento da home | Mecanismo oficial da base a escolher entre os candidatos avaliados na entrega do Guardião (ex.: jail, Capsicum, permissões/usuários dedicados — decisão registrada em ADR novo, com prova) | A da base fixada |
| Instalador gráfico (M2), loja (M3), atualizador (M4), Guardião (M5) | Programas nossos, linguagem a fixar na entrega de cada um (critério: simples de manter, didático no código, boa integração com KDE) | Versão do próprio projeto (SemVer) |
| Build da ISO | Ferramenta oficial de geração de imagem da base + nossos arquivos de camada embutidos (seção 3) | A da base fixada |
| Teste da ISO | Painel de teste rodando a ISO de verdade (virtualização) + máquina real do criador quando ele decidir | Registrado por entrega |

Critérios de fixação (valem para toda linha): fonte oficial, versão estável
(nunca ramo de desenvolvimento para o usuário), hash/assinatura conferidos
quando a fonte oferece, e registro em `versoes.md` com data e motivo.

## 2. Estrutura de pastas completa

Raiz limpa, código por módulo, documentação por tipo, README espelhando as
pastas e README em cada pasta principal. Cada pasta e arquivo entram no
**mapa completo do projeto** (documentação, seção 6) com: o que é, para que
serve, quem gera e se pode editar à mão.

```text
p4uos/
├── README.md                  # visão geral, telas, o que faz/não faz, limitações
├── AGENTS.md                  # regras para qualquer agente replicar (este projeto)
├── CHANGELOG.md               # Keep a Changelog (a partir da 1ª entrega)
├── versoes.md                 # versões fixadas, fontes oficiais, datas (1ª entrega)
├── docs/
│   ├── etapa-04-projeto-conceitual.md
│   ├── etapa-05-projeto-logico.md
│   ├── etapa-06-projeto-fisico.md      # este arquivo
│   ├── etapa-07-planejamento.md
│   ├── conceito-home-isolada.md        # home isolada em detalhe
│   ├── conceito-home-isolada.png
│   ├── circuito-completo.png           # diagrama do circuito inteiro
│   ├── conceito-sistema.png            # imagem conceitual das 4 telas
│   ├── lista-honesta-linux.md          # compatibilidade Linux provada (M7)
│   ├── manual/                         # manual completo para leigo
│   │   └── README.md                   # índice do manual
│   └── adr/                            # decisões de arquitetura (ADR-001…)
│       └── README.md
├── camada/                    # M1 + M6 + M7: configuração declarativa versionada
│   ├── README.md
│   ├── sistema/               # ajustes da base (boot silencioso, serviços…)
│   ├── perfil-kde/            # perfil do desktop limpo (M6)
│   └── compat-linux/          # ativação/configuração do Linuxulator (M7)
├── instalador/                # M2: instalador gráfico
│   └── README.md
├── loja/                      # M3: loja de programas
│   └── README.md
├── atualizador/               # M4: atualização com volta atrás
│   └── README.md
├── guardiao/                  # M5: Guardião da home isolada
│   └── README.md
├── pacotes/                   # lista de programas selecionados, justificada
│   ├── README.md
│   └── selecionados.md
├── assets/                    # artes próprias (nunca substituir: arquivo novo)
│   ├── README.md
│   ├── logo/
│   ├── boot/                  # arte do boot silencioso
│   └── papel-de-parede/
├── scripts/                   # build da ISO, conferências, automações
│   └── README.md
├── tests/                     # testes (unitários/integração/e2e da nossa camada)
│   ├── README.md
│   ├── unitarios/
│   ├── integracao/
│   └── e2e/                   # sobe a ISO e confere o circuito inteiro
└── .github/
    └── workflows/             # CI: testes + conferência de links/docs
```

Regras da árvore: nada de ISO dentro do repositório (ISO é asset de release);
nada de duplicado tipo `v1`/`v1.1` de documento (arquivo vivo único; artes são
a exceção, sempre arquivo novo); arquivo gerado por script é marcado como
gerado no mapa do projeto e nunca editado à mão.

## 3. Build da ISO sem tocar kernel/bootloader

O build monta a imagem em camadas, e a prova de que a base está intocada faz
parte do próprio build:

1. **Obter a base oficial** na versão fixada, da fonte oficial, conferindo o
   hash/assinatura oficial. Sem fonte oficial e hash conferido, o build para.
2. **Não recompilar nem remendar nada da base.** Kernel e bootloader entram
   na imagem exatamente como entregues. Qualquer passo que peça para alterar
   binário/código da base é erro de desenho: parar e reportar.
3. **Embutir a nossa camada**: arquivos de `camada/` (M1/M6/M7), programas
   nossos (M2–M5), pacotes selecionados (`pacotes/selecionados.md`) e artes
   (`assets/`), nos lugares oficiais que a base prevê para configuração e
   programas.
4. **Gerar a ISO** com a ferramenta oficial de imagem da base, bootável em
   UEFI, caindo no instalador gráfico (M2) — e, no modo de teste/ao vivo que
   a entrega definir, direto no login/desktop para o criador experimentar.
5. **Provar a base intocada**: conferir e registrar que kernel/bootloader da
   imagem são idênticos aos oficiais da versão fixada (hash comparado com o
   oficial). O resultado entra no relatório da entrega.
6. **Gerar o SHA256 da ISO** e o guia de teste da entrega. A ISO sai **sem
   compactar**, só como asset da release com tag, depois do teste e do "pode"
   do criador (etapa 7). Nunca dentro do repositório.

O script de build mora em `scripts/`, é comentado didaticamente em português
(intuito, ordem e o que quebra se faltar um passo) e falha alto e claro se
qualquer conferência não bater — nunca gera ISO "mais ou menos".

## 4. Pacotes selecionados (a lista curta, justificada)

Critério: cada programa pré-instalado responde "para que o usuário comum
precisa disso no dia a dia?" em uma frase. Sem resposta, não entra — a loja
existe para o resto. A lista viva e justificada item a item é
`pacotes/selecionados.md`; o desenho inicial é:

| Categoria | O que entra (um por função) | Por quê |
|-----------|-----------------------------|---------|
| Desktop | KDE Plasma + perfil nosso (M6) | O desktop limpo do conceito |
| Arquivos | Gerenciador de arquivos do KDE | Dois cliques, pastas, pendrive |
| Navegador | Um navegador web dos pacotes oficiais | A função nº 1 do dia a dia |
| Documentos | Suíte de escritório dos pacotes oficiais | Abrir/editar documento e planilha |
| Mídia | Um reprodutor de áudio/vídeo e um visualizador de imagens/PDF | Foto, vídeo e PDF sem instalar nada |
| Loja/atualização | M3 + M4 nossos | Instalar e atualizar com um clique |
| Proteção | M5 Guardião (home isolada) | A fronteira dos programas |
| Compatibilidade | M7 Linux configurado | Programa Linux pronto para usar |
| Utilidades mínimas | Editor de texto simples, calculadora, captura de tela, descompactador | O básico que todo mundo procura |

Fora da lista inicial, de propósito: ferramentas de desenvolvimento, servidores,
segundo navegador, suítes duplicadas e qualquer "pode ser útil um dia". Quem
quiser, instala pela loja — já com home isolada criada pelo Guardião.

## 5. Segurança

- **Base oficial e canais oficiais**: atualização da base e dos pacotes só
  pelos canais oficiais; hash/assinatura conferidos no build e na atualização.
- **Usuário comum sem poder de administrador** no dia a dia; ação
  administrativa pede a senha definida na instalação, em tela clara.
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

Manual completo para leigo em `docs/manual/` (visão geral, como usar, como
compilar, como gerar a ISO testável, arquitetura a fundo, guia do
código-fonte, glossário, problemas comuns, limitações/escopo, requisitos
funcionais/não funcionais/inversos); README da raiz com todas as telas em
captura real, acesso de teste quando houver, o que faz/não faz, limitações e
apontamentos; mapa completo de pastas/arquivos com cobertura conferida;
README em cada pasta principal; código comentado didaticamente em português;
diagramas Mermaid/C4 versionados com o código; ADRs em `docs/adr/`;
CHANGELOG a cada release. Regras completas no [`AGENTS.md`](../../AGENTS.md),
seção 6.

## 7. Plano de testes

Pirâmide de testes sobre **a nossa camada** (a base oficial é testada pelo
fabricante; nós provamos que não a quebramos e que a experiência funciona),
com rastreabilidade requisito → teste e CI verde antes de qualquer merge:

| Nível | O que prova | Exemplos |
|-------|-------------|----------|
| **Unitários** (`tests/unitarios/`) | Peças nossas isoladas | Regras do Guardião (o que pode atravessar), filtro da lista de sensíveis na cópia da estrutura (sensível marcado nunca copia; estrutura copia), leitura da lista honesta pela loja, idempotência da camada |
| **Integração** (`tests/integracao/`) | Módulos conversando pelos contratos da etapa 5 | Loja instala → Guardião cria pasta isolada; atualizador registra estado e volta atrás |
| **E2E na ISO** (`tests/e2e/`) | O circuito inteiro, como o usuário vive | Sobe a ISO: boot silencioso → Esc mostra detalhes → login → desktop limpo → dois cliques abre programa isolado → sincroniza arquivo → loja instala → atualiza |
| **Conferências de build** | Base intocada e artefato íntegro | Hash do kernel/bootloader igual ao oficial; SHA256 da ISO; links e mapa de arquivos conferidos |
| **Teste do criador** | A experiência real, no painel e/ou na máquina dele | Abrir, ver, parar, reiniciar o painel; instalar e usar; só publica com o "pode" dele |

Critérios de passagem: CI verde, e2e do circuito completo verde, captura real
comparada com a imagem conceitual (visual idêntico ao conceito, sem texto
cortado nem arte serrilhada) e lista honesta atualizada com o que foi provado
na versão da entrega. Teste que falha não é "quase": ou corrige, ou a entrega
não publica, com rollback para a última tag boa se algo já tiver ido ao ar.

## 8. O que esta etapa entrega para a próxima

- Tecnologias escolhidas e versões **a fixar com evidência** na primeira
  entrega (seção 1), sem fingir prova que ainda não existe.
- Árvore de pastas completa (seção 2) e build da ISO que prova a base
  intocada (seção 3).
- Critério e desenho inicial dos programas selecionados (seção 4).
- Regras de segurança (seção 5), moradia da documentação (seção 6) e plano de
  testes com rastreabilidade (seção 7) — insumos diretos das entregas e dos
  critérios de aceite da etapa 7.
