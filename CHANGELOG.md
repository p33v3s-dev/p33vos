# Changelog

> **Referência dos módulos (M1–M8):** [M1 — Configuração](src/m1-configuracao/README.md) · [M2 — Instalador](src/m2-instalador/README.md) · [M3 — Loja](src/m3-loja/README.md) · [M4 — Atualizador](src/m4-atualizador/README.md) · [M5 — Guardião](src/m5-guardiao/README.md) · [M6 — Perfil KDE](src/m6-perfil-kde/README.md) · [M7 — Linux invisível](src/m7-linux/README.md) · [M8 — Wine invisível](src/m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](docs/circuitos/README.md).

Todas as mudanças relevantes do P4UOS, no formato Keep a Changelog e
versionamento semântico.

## [Não lançado]

- **Super profissional e super completo**, a pedido do criador em 2026-12-28: nova parte `docs/governanca-e-qualidade/` com índice e documentos de **riscos** (dono e resposta), **qualidade e testes** (pirâmide e portões), **segurança e privacidade**, **acessibilidade e idiomas**, **suporte e manutenção** (dono por peça), **versionamento e releases** (rollback) e **rastreabilidade completa** decisão → requisito → circuito → módulo → prova; requisitos RF-66/RNF-18/RI-26 e RNF-13 elevado; registrado em AGENTS (D22 + checklist) e etapa 1 (D-21); conferidor agora também reprova documento substantivo sem diagrama. Nada inventado, limites honestos. Nada implementado ainda.

- **Referência dos módulos M1–M8 em toda a documentação**, a pedido do criador em 2026-12-28: legenda com nome e link de cada módulo logo após o título de **todos os arquivos** de documentação; **tabela completa** (código, nome, função em linguagem simples, pasta em `src/` e circuito correspondente) no README, AGENTS, etapas 1–7, índice e cada circuito 00–09, manual e `src/`; títulos de circuito nomeando o módulo e primeira citação sempre com o nome junto (ex.: M5 — Guardião). Registrado em AGENTS (D21 + checklist), etapa 1 (D-20) e requisitos (RF-65); o conferidor agora reprova Markdown sem a referência.

- **Diagramas para tudo** pedidos pelo criador em 2026-12-28: entender vendo — fluxogramas, casos de uso, contexto C4, sequência e estados em **Mermaid versionado** varridos por toda a documentação (README, AGENTS, etapas 1–7, circuitos 00–09, manual, conceito, guias de pasta e mapa), cada diagrama respondendo uma pergunta real, sem desenho decorativo. Registrado em AGENTS (D20), etapa 1 (D-19) e requisitos (RF-64).

- **Contas e segurança — usuário comum primeiro** aprovados pelo criador em 2026-12-28: **uma conta só** criada na instalação, **comum no dia a dia**; elevação com senha **só no momento certo**, em janela do sistema com **frase simples**, poder acabando ao terminar a ação; **`root` trancado, sem login direto**; **programa isolado sem poder admin**; **família opcional** com contas/cofres separados; **empresa registrada só como futuro** (contas, regras, aprovação remota, cadastro central, suporte registrado), fora do escopo inicial. Novo circuito `docs/circuitos/09-contas-e-seguranca.md`, registrado em AGENTS (D19 + checklist), etapas 1/3/4/5/6/7 (RF-59…RF-63, RNF-17, RI-25, UC-11, ADR-009), README e manual. Nada implementado ainda.

- **Estratégia de leveza e fluxo super leigo** aprovados pelo criador em 2026-12-28: bases Debian/Rocky **mínimas**, **baixadas só no primeiro uso de cada família**, **compartilhadas** entre contêineres, **dormindo e liberando memória**, **compressão/deduplicação**, **limpeza automática** e desinstalar **devolvendo o espaço**; dois cliques num `.deb`/`.rpm` abre janela simples com nome/desenho do programa e botão grande **Instalar**, barra com frases de gente, **Pronto!**/**Abrir agora**, ícone, **nenhuma palavra técnica** e erro em linguagem simples. Registrado em AGENTS (D18 + checklist), etapas 1/3/4/5/6/7 (RF-58, RNF-15/RNF-16, RI-24), circuito Linux, README e manual. Nada implementado ainda.

- Desenho Windows aprovado pelo criador em 2026-12-28: **Wine invisível** escondido na camada e configurado de fábrica — dois cliques em `.exe`/`.msi` instala isolado no contêiner da aplicação e cria ícone, sem nenhuma tela, nome ou erro do Wine para a pessoa comum; mensagem simples antes quando não funcionar; **lista honesta** obrigatória; **VM Windows invisível só com licença do próprio usuário, nunca distribuir Windows/Microsoft**; terminal avançado atrás de confirmação com ponto de volta. Novo circuito `docs/circuitos/08-windows.md` (M8), registrado em AGENTS (D17 + checklist), etapas 1/3/4/5/6/7, README e manual. Nada implementado ainda.

- Desenho Linux novo aprovado pelo criador em 2026-12-28: compatibilidade por **máquina virtual invisível** em vez de depender só do Linuxulator; bases compartilhadas **Debian (`.deb`)** e **Rocky (`.rpm`)** dormindo até serem chamadas; **contêiner isolado por aplicação**; dois cliques instala dependências dentro do contêiner e cria ícone, **loja opcional**; desinstalar remove o contêiner perguntando guardar arquivos; **terminais específicos** para usuário avançado (FreeBSD/Debian/Rocky/contêiner) atrás de confirmação, sem alcançar a home oficial, com ponto de volta. Registrado em AGENTS (D16 + checklist de replicação), etapas 1/3/4/5/6/7, circuito `docs/circuitos/06-linux.md`, README e manual. Nada implementado ainda.

- Correção da vitrine do repositório em 2026-12-28: `.github/README.md` renomeado para `.github/COMUNIDADE.md`, porque o GitHub exibe o README da pasta `.github` com prioridade sobre o README principal da raiz; com o novo nome, quem entra no repositório volta a ver o README principal do P4UOS. Links e mapa atualizados.

- Parte dedicada só para os circuitos do projeto, a pedido do criador em 2026-12-28: `docs/circuitos/` com índice e um documento por circuito (geral, boot/login, instalador, home isolada/Guardião, sincronização, atualização, Linux, contratos e fronteiras), cada um com diagrama Mermaid, passo a passo, falhas e rastreabilidade; conteúdo migrado e expandido de `docs/arquitetura/circuitos-logicos.md`, caminho antigo mantido como apontamento; link visível no README raiz.

- Plano em partes aprovado pelo criador em 2026-12-28 e registrado na etapa 7 (seção 2.1): Parte 1 instalador gráfico nosso sobre ferramentas oficiais; Parte 2 bootloader apenas configurado (boot silencioso/logo/Esc), sem modificar; Parte 3 kernel apenas configurado/ligando recursos oficiais (Linux, isolamento, drivers), sem modificar; sem se prender a dar suporte a nada da base, sistema base completo e oficial, atualização trocando a base e reaplicando a camada, cada parte entrega pequena testável com volta atrás. Nada implementado ainda.

- Documentação completa para leitura do criador: etapas 5 (lógico), 6 (físico) e 7 (planejamento) elevadas e coerentes com o conceitual aprovado e a matriz de viabilidade; instalador em duas camadas (cara nossa, motor oficial); manual para leigo em `docs/manual/`; README com links visíveis para conceitual/lógico/físico/planejamento/manual; mapa com cobertura total. Decisão registrada: só criar o sistema depois que estiver tudo redondo.

- Projeto conceitual (etapa 4) aprovado pelo criador em 2026-12-28, incluindo a matriz de viabilidade; ajustes futuros entram registrados e varridos nos documentos afetados.
- Matriz de viabilidade honesta no projeto conceitual (etapa 4, seção 14): o que dá só com a nossa camada, o que dá com limite e o que não dá sem mexer na base/sem o fabricante, com requisitos inversos RI-19…RI-22 e fronteiras nos circuitos lógicos.
- MVP "liga e entra": ISO sobre FreeBSD 15.2-RELEASE oficial intocado, boot provado em QEMU+OVMF, aguardando teste do criador.
- Reorganização de pastas em padrão de grande porte, imagem conceitual v2, projeto conceitual e circuitos lógicos elevados, mapa completo do projeto.

### Adicionado

- Especificação completa do **P4UOS** (*Private for you OS*), nome fechado
  pelo criador em 2026-12-28: etapas 1 a 7 da metodologia, conceito da home
  isolada (que nasce como cópia da estrutura da home principal, sem o
  sensível), diagramas e imagem conceitual. Estado: especificação; nada
  implementado ainda.
