# Changelog

Todas as mudanças relevantes do P4UOS, no formato Keep a Changelog e
versionamento semântico.

## [Não lançado]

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
