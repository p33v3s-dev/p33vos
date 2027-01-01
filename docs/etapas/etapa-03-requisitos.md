# Etapa 3 — Requisitos

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** tudo que o sistema tem que fazer, não pode fazer e como provar que fez.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Projeto:** **P33VOS** (codinome forte da família P33V3S), sistema baseado em FreeBSD;
> nome fechado pelo criador em 2026-12-28.
> **Estado:** especificação publicada; nada implementado ainda.
> **Fontes:** decisões D-01…D-22 da etapa 1 (24–29/12/2026) e evidências da
> etapa 2 (incluindo a conferência de premissas D-22: pkgbase + Wayland). Cada requisito aponta sua origem; cada critério de aceite é
> verificável (teste, captura real ou conferência de documento).
> **Como ler:** **RF** = requisito funcional (o que o sistema faz);
> **RNF** = requisito não funcional (como ele deve ser: simples, seguro,
> leve…); **RN** = regra de negócio/decisão que manda nos demais;
> **RI** = requisito inverso (o que o sistema **não** deve fazer nem
> prometer). Prioridade: **Essencial** (sem isso não é o sistema),
> **Importante** (entra no caminho até a primeira versão completa),
> **Desejável** (depois, sem quebrar o resto).

---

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


## 1. Atores

| Ator | Quem é | O que precisa |
|---|---|---|
| Pessoa usuária | Pessoa comum, leiga, acostumada aos programas .exe/.msi | Instalar, ligar, abrir programas, atualizar — sem terminal |
| Família (opcional) | Outras pessoas da casa, cada uma com sua conta | Cofre próprio, sem enxergar o dos outros; só a conta designada aprova administrador |
| Empresa (futuro) | Funcionários e setor de informática | Registrado para depois: contas, regras, aprovação remota, cadastro central — fora do escopo inicial (D-18) |
| Criador | Quem projeta, testa e aprova | Testar a ISO real antes de publicar; aprender explicando de volta |
| Fabricante (FreeBSD) | Mantém kernel/base oficiais | Continuar sendo o suporte da base (D-02) |
| Programa | Aplicativo nativo ou Linux | Rodar sem enxergar a home real, salvo o que foi sincronizado |
| Agente de IA | Constrói dentro do escopo aprovado | Seguir metodologia, mostrar antes de publicar |

## 2. Regras de negócio (RN) — decisões que mandam

| ID | Regra | Origem | Critério de aceite |
|---|---|---|---|
| RN-01 | A base é o FreeBSD **oficial**; nossa parte é camada/módulos separados, com remendo só pela exceção de D-23 | D-01, D-02, D-23 | Inventário separa base, camada, módulos e remendos; nenhuma divergência silenciosa |
| RN-02 | **Não damos suporte ao kernel**; problema da base é reportável ao fabricante | D-02, D-23 | Dono por peça documentado; remendo excepcional tem dono/prazo e não vira kernel próprio |
| RN-03 | Atualizar = **trocar a base oficial** + reaplicar a camada | D-02 | Teste de atualização em VM: base nova + camada reaplicada + dados intactos |
| RN-11 | **Caminho oficial recomendado manda:** base instalada/atualizada por **pkgbase** (método recomendado do fabricante na 15.2) e desktop em **sessão Wayland** (única do Plasma 6.8); `freebsd-update` só transição e sessão X11 nunca prometida | D-22 | RF-67/RF-68 provados; varredura da documentação sem premissa velha (conferidor) |
| RN-04 | Recurso novo sobe os **degraus**: camada → módulo separado nas portas oficiais → pacote oficial/contribuir ao fabricante → remendo mínimo isolado inevitável; **fork divergente proibido** | D-03, D-23 | Cada recurso registra degrau, alternativa descartada e prova |
| RN-05 | **P33VOS** é o codinome forte da família P33V3S (D41); o **nome oficial** será elegante, bonito, comercial e digno de distribuição, ainda em aberto, sem semelhança com marca de terceiro | D-11, D-35 | Checagem formal de marca antes de fechar; busca limpa não é liberação jurídica |
| RN-06 | Nenhum candidato é nome oficial antes da escolha do criador e da checagem formal de marca; P4UOS é só codinome histórico | D-35 | Documentos usam P33VOS como codinome e declaram nome oficial elegante em aberto |
| RN-07 | Projeto de **aprendizado, não vender** | D-13 | README/manual declaram o propósito; nenhum canal de venda |
| RN-08 | Publicar só com aprovação do criador, mostrando antes; ISO como asset de release **sem compactar**, com SHA256 e guia de teste | D-10, D-14 | Checklist de publicação conferido item a item |
| RN-09 | No GitHub vai **só o trabalho próprio (< 1 GB)**; ISO de release respeita o **limite de 2 GiB** por arquivo | D-10 | Tamanho do repositório e da ISO medidos e registrados a cada release |
| RN-12 | **Fork suave (sistema derivado):** cópia nossa colada na base oficial; mudança complexa mora na camada/módulo separado; correção/versão oficial é trazida para dentro, reaplica peças e só publica com teste automático verde; nunca afastar até virar suporte eterno | D-23, D-26 | Troca simulada de base com inventário, reaplicação e portão verde/vermelho provados |
| RN-10 | Documentos públicos falam só “o criador” (exceção: copyright da LICENSE, se publicado) | D-14 | Varredura de nome pessoal antes de publicar: zero ocorrências fora da exceção |

## 3. Requisitos funcionais (RF)

### 3.1 Instalação e primeira entrada

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-01 | Instalar **só por interface gráfica**, ritmo próximo/próximo/concluir, sem terminal e sem pergunta técnica | Essencial | D-05 | Pessoa leiga (ou roteiro simulando leigo) instala em VM do início ao login sem abrir terminal; capturas de todas as telas |
| RF-02 | Instalador pergunta só o necessário em linguagem simples: idioma/teclado, disco, nome/senha da pessoa, rede Wi-Fi | Essencial | D-05 | Lista de telas conferida; nenhuma tela pede termo técnico sem explicação |
| RF-03 | Instalador **avisa antes de apagar** qualquer disco, mostrando qual disco e o que será perdido, com confirmação clara | Essencial | D-05 | Teste em VM: cancelar nessa tela não altera o disco |
| RF-04 | Instalador detecta hardware sem suporte conhecido (Wi-Fi/GPU) e **avisa antes de concluir**, em linguagem simples | Importante | D-04, D-05 | Em VM/hardware de teste sem suporte, o aviso aparece; com suporte, não aparece |
| RF-05 | Ao terminar, o sistema reinicia e cai na **tela de login gráfica**, pronta para uso, sem pós-configuração manual | Essencial | D-05, D-08 | Primeiro boot pós-instalação chega ao login KDE sem passo manual |
| RF-67 | **Base por pkgbase como caminho principal:** o instalador (M2) instala a base empacotada e o atualizador (M4) atualiza **base e programas pelo mesmo gerenciador `pkg`**, com **ponto de volta ZFS criado antes**; `freebsd-update` existe só como **caminho de transição registrado**, nunca o principal nem promessa ao usuário comum | Essencial | D-22 | Instalar e atualizar em VM pelo caminho pkgbase; inventário mostra base como pacotes oficiais; falha forçada volta ao ponto ZFS; nenhum fluxo principal chama `freebsd-update` |
| RF-06 | Existe **login/senha de demonstração** documentados no README para testar sem criar conta (deixando claro que é demonstração) | Importante | D-14 | README traz acesso de teste; login de demonstração funciona na ISO de teste |

### 3.2 Ligar, entrar e usar (simples para quem só quer usar)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-07 | Ligar mostra **abertura limpa** (logo/animação própria), **sem nenhum log de inicialização visível** | Essencial | D-05 | Vídeo/capturas do boot em VM: zero linhas de log até o login |
| RF-08 | **Esc** durante a abertura mostra os **detalhes reais** da inicialização; Esc de novo volta à abertura limpa | Essencial | D-05 | Teste em VM gravado: Esc alterna nos dois sentidos, sem reiniciar |
| RF-09 | Login gráfico simples (nome/foto + senha), no padrão que a pessoa já conhece, com arte própria | Essencial | D-05, D-08 | Captura real da tela de login aprovada pelo criador |
| RF-10 | Área de trabalho **KDE Plasma** limpa: barra, menu de programas, relógio/data, poucos ícones | Essencial | D-07, D-08 | Captura real da área de trabalho; inventário de ícones/programas conferido |
| RF-68 | **Sessão Wayland desde o nascimento:** login **SDDM sob KWin Wayland** e desktop Plasma 6.8 em sessão Wayland (sem sessão X11); **M8 — Compatibilidade isolada** roda em **Wayland direto por padrão**, com **Xwayland automático só quando o programa exigir** (D34/RF-76), e programas X11 antigos rodam via **Xwayland**, com **teste próprio na lista honesta** cobrindo compartilhamento de tela, GPU e captura antes de anunciar | Essencial | D-22, D-08 | Sessão conferida como Wayland no login e no desktop (captura/registro); programa X11 e `.exe` de teste abrem em Wayland direto por padrão, com Xwayland automático se exigir; itens de tela/GPU/captura constam da lista honesta com versão e data |
| RF-11 | **Dois cliques abre** programa e arquivo; clique único seleciona | Essencial | D-05 | Roteiro de teste no gerenciador de arquivos e na área de trabalho |
| RF-12 | Arquivos comuns abrem no programa certo com dois cliques (foto, música, vídeo, documento, PDF) | Essencial | D-07 | Um arquivo de cada tipo abre no programa selecionado, sem perguntar |
| RF-13 | Desligar/reiniciar/suspender por botões visíveis, sem terminal | Essencial | D-05 | Roteiro de teste das três ações em VM/hardware suportado |

### 3.3 Programas selecionados — um de cada (D-07)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-14 | Vem **um navegador** que roda bem nativamente, pronto ao abrir | Essencial | D-07 | Navegador abre página real na ISO de teste; é o único navegador pré-instalado |
| RF-15 | Vêm os programas KDE de **arquivos, fotos, música e vídeo** — um de cada | Essencial | D-07, D-08 | Inventário da ISO: exatamente um de cada tipo, todos abrindo |
| RF-16 | Vem **um programa de documentos** (texto/planilha/apresentação) | Essencial | D-07 | Criar, salvar e reabrir documento de teste |
| RF-17 | Vem **um leitor de PDF** | Essencial | D-07 | Abrir PDF de teste com duas páginas e rolar/zoom |
| RF-18 | **Não há loja de instalação** (sem catálogo, servidor nem curadoria nossos — D-29): vêm os poucos programas selecionados de fábrica dos pacotes oficiais e o resto entra por **dois cliques** no arquivo baixado da **fonte oficial** (`.deb` no M7, `.exe`/`.msi` no M8), isolado | Essencial | D-07, D-29 | Inventário da ISO sem loja/catálogo nosso; programa de teste instala só por dois cliques da fonte oficial, isolado |
| RF-19 | Vem **atualizações/configurações** em lugar visível e simples (um centro, linguagem leiga) | Essencial | D-05, D-07 | Abrir o centro e ver estado de atualização sem terminal |
| RF-20 | Cada programa pré-instalado tem **justificativa de uso diário** registrada | Importante | D-07 | Lista de programas com justificativa conferida a cada release |

### 3.4 Hardware se resolve sozinho (dentro do suportado)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-21 | Vídeo, som, rede cabeada, teclado/mouse e USB comuns funcionam **sem configuração manual** no hardware suportado | Essencial | D-05 | Roteiro em VM + hardware real suportado: tudo funciona no primeiro login |
| RF-22 | Wi-Fi suportado é detectado e a pessoa só escolhe a rede e digita a senha | Essencial | D-05 | Conectar em rede de teste só pela interface gráfica |
| RF-23 | Impressora/pen drive comuns são reconhecidos ao plugar, com aviso simples | Desejável | D-05 | Plugar pen drive de teste: aparece e abre com dois cliques |
| RF-24 | Existe **lista de hardware suportado/testado** na documentação e no README | Importante | D-04, D-14 | Lista publicada junto da ISO, com data e versão testada |

### 3.5 Programas Linux de fábrica (D-04, D-15)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-25 | Compatibilidade Linux vem **pronta de fábrica**, sem a pessoa configurar nada: caminho principal é a **VM Linux invisível** (D-15); Linuxulator oficial pode ser caminho leve complementar | Essencial | D-04, D-15 | Na ISO recém-instalada, programa Linux da lista abre sem nenhum passo de configuração |
| RF-26 | Programa Linux da lista aparece e abre **como programa comum** (ícone, dois cliques) | Importante | D-04, D-05 | Abrir pela área de trabalho/menu, sem terminal |
| RF-27 | Existe **lista honesta de compatibilidade**: funciona / funciona com ressalva / **não funciona**, com versão e data do teste | Essencial | D-04 | Lista no README/manual; cada item tem evidência de teste (captura/registro) |
| RF-28 | Programa Linux que não funciona mostra **mensagem simples e honesta**, sem erro técnico cru | Importante | D-04, D-05 | Forçar falha de teste: mensagem leiga aparece, sistema continua usável |
| RF-48 | Existem **uma base Linux compartilhada** em VM invisível — **Debian para `.deb`** — dormindo até ser chamada e acordando sozinhas; a pessoa nunca vê nem gerencia a VM | Essencial | D-15 | Clicar num `.deb` de teste: cada um abre na base Debian, sem nenhuma tela de VM |
| RF-49 | **Dois cliques** num `.deb` instala tudo sozinho: cria **contêiner isolado** da aplicação, instala dependências e ambiente de execução **dentro do contêiner**, cria ícone e abre como programa comum; **não há loja** (D-29) | Essencial | D-15, D-05 | Pacote de teste com dependência: instala e abre só com dois cliques, sem pergunta técnica; ícone aparece |
| RF-50 | Cada aplicação Linux roda **isolada** no seu contêiner: não enxerga outras aplicações nem a home oficial; arquivo só atravessa pela sincronização aprovada | Essencial | D-15, D-09 | Teste: aplicação lista seu contêiner e não vê home oficial nem contêiner vizinho |
| RF-51 | **Desinstalar = remover o contêiner** (programa, dependências e sujeira somem juntos), perguntando antes, em linguagem simples, se guarda os arquivos salvos | Essencial | D-15 | Desinstalar aplicação de teste: contêiner some sem resto; arquivos guardados chegam à home oficial só se aprovados |
| RF-58 | **Fluxo super amigável para usuário super leigo:** dois cliques num `.deb` abre janela simples com **nome e desenho do programa e botão grande Instalar**; barra de progresso com **frases de gente** (“preparando”, “instalando”, “quase lá”); fim com **Pronto!** e botão **Abrir agora**, ícone criado; **nenhuma palavra técnica** na tela (dependência, repositório, contêiner, VM) e erro só em **linguagem simples**, dizendo o que fazer, sem código de erro | Essencial | D-17, D-05 | Roteiro com pessoa leiga de teste: instalar `.deb` só clicando; captura das telas sem jargão; falha forçada mostra frase simples e saída clara |
| RF-52 | Usuário avançado tem **terminais específicos** — sistema FreeBSD, Debian e contêiner da aplicação — atrás de confirmação, sem alcançar a home oficial e com **ponto de volta** | Importante | D-15 | Abrir cada terminal pede confirmação; dentro do contêiner não se alcança a home oficial; restaurar ponto de volta desfaz mexida de teste |

### 3.5.1 Programas .exe/.msi com compatibilidade isolada (D-16)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-53 | **Wine escondido na camada, configurado de fábrica**: a pessoa comum nunca vê tela, nome ou erro do Wine | Essencial | D-16, D-05 | Instalar/abrir programa de teste: nenhuma tela ou mensagem menciona Wine |
| RF-54 | **Dois cliques** num `.exe`/`.msi` instala **isolado no contêiner da aplicação**, cria ícone e abre como programa comum; desinstalar remove o contêiner perguntando guardar arquivos | Essencial | D-16, D-09 | Pacote de teste instala e abre só com dois cliques; contêiner não vê home oficial nem vizinho; desinstalar sem resto |
| RF-55 | **Lista honesta de programas .exe/.msi** (funciona/ressalva/não funciona/não testado, versão e data); fora dela, **mensagem simples antes**, sem erro técnico cru | Essencial | D-16 | Programa fora da lista é barrado antes com mensagem leiga; lista confere com testes |
| RF-56 | **VM de sistema proprietário de terceiro só com licença do próprio usuário**; o P33VOS nunca distribui sistema proprietário de terceiro, chave ou material do fabricante de terceiro | Essencial | D-16 | Inventário da ISO/repositório sem material do fabricante de terceiro; fluxo de VM pede a licença da pessoa |
| RF-57 | Terminal avançado do contêiner .exe/.msi atrás de confirmação, sem alcançar a home oficial e com **ponto de volta** | Importante | D-16 | Abrir pede confirmação; dentro não se alcança a home oficial; restaurar desfaz mexida de teste |

### 3.6 Home isolada por programa (D-09)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-29 | Cada programa roda com **home isolada própria**, sem enxergar a home real da pessoa | Essencial | D-09 | Teste: programa de teste lista sua home e **não** vê arquivos da home real |
| RF-30 | Isolamento é **nos dois sentidos**: a pessoa também só leva arquivo para o programa (e traz de volta) escolhendo explicitamente | Essencial | D-09 | Teste: sem sincronizar, arquivo novo do programa não aparece na home real, e vice-versa |
| RF-31 | Home isolada é **temporária por padrão**: ao fechar/destruir, some o que não foi sincronizado | Essencial | D-09 | Teste: criar arquivo no programa, fechar sem sincronizar, reabrir — arquivo não está lá |
| RF-32 | A pessoa pode tornar a home de um programa **permanente** (opcional, por programa) | Importante | D-09 | Ligar “permanente” para um programa; dados sobrevivem a fechar/reabrir e a reiniciar |
| RF-33 | Antes de destruir, o sistema oferece **sincronizar tudo ou parte** (escolher arquivos/pastas) para a home real | Essencial | D-09 | Teste: sincronizar só um de dois arquivos; só ele chega à home real |
| RF-34 | **Recuperação só pela porta oficial**: restaurar/sincronizar passa pelo fluxo visível ao usuário, nunca por atalho que fure o isolamento | Essencial | D-09 | Revisão do desenho + teste: nenhum caminho alternativo expõe a home real ao programa |
| RF-35 | A pessoa entende o estado de cada programa (temporário/permanente, o que será destruído) em linguagem simples, antes de confirmar | Importante | D-05, D-09 | Capturas das telas de sincronização/confirmação aprovadas pelo criador |
| RF-47 | A home isolada **nasce como cópia da estrutura da home principal** (pastas, configurações comuns, fontes, tema, idioma) **sem compartilhar o sensível**: documentos, fotos, senhas, chaves, histórico e arquivos pessoais **nunca copiam por padrão**, por uma **lista segura de fábrica ajustável pela pessoa** (ajuste registrado, vale para os nascimentos seguintes); a cópia é de verdade, não atalho/espelho, e a escrita do programa fica nela até a sincronização aprovada | Essencial | D-09 (ajuste de 27/12/2026) | Teste com home principal povoada de itens sensíveis marcados e tema/idioma/fonte configurados: caixa nova tem a estrutura e **zero** itens marcados; escrever na cópia não altera a home principal; ajustar a lista muda só a caixa seguinte (HI-CA-14) |

### 3.6.1 Contas e segurança — usuário comum primeiro (D-18)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-59 | Na instalação a pessoa cria **uma conta só** (nome e senha), **comum no dia a dia** e autorizada a aprovar administrador com a própria senha; uso diário não pede senha nem roda com poder admin | Essencial | D-18, D-05 | Instalar criando uma conta; navegar/abrir programa/salvar arquivo sem pedido de senha e sem poder admin |
| RF-60 | **Elevação só no momento certo:** ação de administrador abre janela **do sistema** com **frase simples** dizendo o que vai acontecer; a senha libera **só aquela ação** e o poder **acaba ao terminar**; cancelar/senha errada não faz a ação nem quebra nada | Essencial | D-18 | Ação admin de teste: frase clara, senha, ação feita e poder encerrado; repetir pede senha de novo; cancelar não altera o sistema |
| RF-61 | **`root` trancado, sem login direto** no uso normal (gráfico, terminal comum ou rede); recuperação é caminho guiado e registrado do sistema, nunca entrar como chefe | Essencial | D-18 | Tentar login direto como root é recusado; caminho de recuperação guiado documentado e testado |
| RF-62 | **Programa isolado sem poder de administrador:** não desenha pedido de senha, não pede elevação por conta própria e não alcança a home oficial | Essencial | D-18, D-09 | Programa de teste não eleva, não finge a janela do sistema e não lê a home oficial |
| RF-63 | **Família opcional:** contas separadas, cada uma com seu **cofre**, sem enxergar o dos outros; só a conta **designada** aprova administrador. **Empresa é futuro registrado** (contas, regras, aprovação remota, cadastro central, suporte registrado sem abrir cofre pessoal), **fora do escopo inicial** | Importante (família) / Desejável (empresa, futuro) | D-18 | Conta de família não vê cofre da outra nem eleva sem designação; escopo inicial sem telas/regras de empresa; desenho futuro registrado no circuito 09 |

### 3.7 Atualização, programas de fábrica e recuperação (sem loja, D-29)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-36 | Atualização do sistema e dos programas é **simples** (aviso visível, poucos cliques, progresso claro) | Essencial | D-05 | Atualizar ISO de teste em VM só pela interface gráfica |
| RF-37 | Antes de atualizar, o sistema cria **ponto de volta** (snapshot/ambiente de boot); se der errado, **volta atrás** em poucos cliques | Essencial | D-02, D-05 | Simular atualização quebrada em VM e restaurar o estado anterior |
| RF-38 | Atualização troca a **base oficial** (por pkgbase, RF-67) e reaplica a camada **sem perder dados** da pessoa | Essencial | D-02, D-22 | Arquivos e configurações de teste intactos após atualizar |
| RF-39 | Programas (M3) vêm e atualizam pelos **pacotes oficiais** (`pkg`) por baixo, junto da base por pkgbase; nenhum catálogo/servidor nosso | Essencial | D-03, D-07, D-29 | Programa de fábrica consta como pacote oficial; atualizar não depende de serviço nosso |
| RF-40 | Sem internet, o sistema continua usável e a atualização **explica** a situação sem erro técnico | Importante | D-05 | Teste offline em VM: mensagem simples, nenhum travamento |

### 3.8 Documentação e entrega (D-14, D-19, D-20, D-21)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-41 | **Manual completo para leigo** fora do código (usar, instalar, gerar/testar ISO, arquitetura, guia do código, glossário, problemas comuns, limitações, requisitos) | Essencial | D-14 | Índice do manual conferido item a item |
| RF-42 | **Mapa completo de pastas/arquivos** (o que é, para que serve, quem gera, pode editar à mão), README nas pastas principais | Essencial | D-14 | Conferência de cobertura: 100% das pastas/arquivos do projeto no mapa |
| RF-43 | **Código comentado passo a passo** em português (intuito, ordem, o que quebra se faltar) | Essencial | D-14 | Revisão de código: conjuntos de comandos comentados como conjunto |
| RF-44 | **README com todas as telas**, login/senha de teste, o que faz, o que **não** faz, limitações, requisitos e apontamentos para o manual/código | Essencial | D-14 | Checklist do README conferido a cada release |
| RF-45 | Toda release tem **ISO testável** (asset sem compactar) + **SHA256** + **guia de teste** | Essencial | D-10, D-14 | Baixar a ISO da release, conferir hash, seguir o guia até o login |
| RF-46 | **Lista honesta** (Linux e hardware) atualizada a cada release com o que foi provado | Importante | D-04 | Diff da lista entre releases bate com os testes registrados |
| RF-64 | **Diagramas para tudo:** cada tema/circuito/etapa substantivo traz diagrama **Mermaid versionado** no tipo certo (fluxograma, casos de uso, C4, sequência, estados), respondendo uma pergunta real e atualizado junto com o texto; guia de pasta traz mapa da peça | Essencial | D-19 | Varredura: nenhum documento substantivo sem diagrama; nenhum diagrama decorativo, quebrado ou desatualizado (CHANGELOG/LICENSE excetuados) |
| RF-66 | **Governança e qualidade de grande empresa:** registro de riscos com dono e resposta, pirâmide de testes com portões de qualidade, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção com dono por peça, versionamento/releases com rollback e rastreabilidade completa decisão → requisito → circuito → módulo → prova, em `docs/governanca-e-qualidade/` | Essencial | D-21 | Índice da pasta conferido item a item; nenhum risco/requisito órfão; portões verdes antes de publicar |
| RF-69 | **Onde a mudança complexa mora:** toda mudança complexa é classificada e implementada na ordem camada **M1 — Configuração** a **M8 — Compatibilidade isolada** → módulo separado nas portas oficiais → pacote oficial/contribuição ao fabricante → remendo mínimo isolado só quando inevitável, com inventário, dono, motivo, teste, revisão e plano de saída | Essencial | D-23 | Registro por mudança mostra degrau e alternativas; nenhum remendo sem ciclo de vida completo |
| RF-70 | **Atualização oficial sem segurar correção:** a cada base/correção oficial, montar base nova + camada + módulos + remendos ainda justificados, rodar teste automático de boot/circuitos/regressão e publicar só verde; peça incompatível é corrigida, desligada com aviso ou removida | Essencial | D-23 | Simulação com base nova e falha forçada: verde publica, vermelho bloqueia; correção oficial não fica retida por peça nossa |
| RF-72 | **Ciclo de vida seguro da base Linux:** criar VM com ISO/base correta Debian (`.deb`) de origem oficial verificada; monitorar nova versão e correção crítica; atualizar ou refazer VM/base com ponto de volta, preservar/migrar contêineres e arquivos aprovados, testar antes de trocar e avisar em frase simples | Essencial | D-25 | Simulação de versão nova/correção crítica: origem/hash conferidos, reconstrução com volta atrás, contêiner abre igual, aviso simples registrado |
| RF-73 | **Fork suave simples + VM Linux só com Debian:** poucas peças nossas separadas, **sem mexer no kernel no começo**; atualização oficial reaplica/testa/publica só verde. **M7 — Linux invisível** usa **só base Debian mínima oficial verificada**, contêiner isolado por programa `.deb` com dois cliques, dorme sem uso e reconstrói em correção crítica com ponto de volta | Essencial | D-27 | Inventário das peças do fork sem remendo de kernel inicial; `.deb` de teste instala/abre isolado; base dormindo sem uso; reconstrução crítica simulada com volta atrás |
| RF-71 | **Bootloader amigável:** cara nossa sobre o bootloader oficial, logo animada própria, abertura silenciosa sem logs, **Esc** com detalhes e menu simples por teclado (Continuar, Ver detalhes, Voltar à versão anterior, Desligar), passagem limpa ao login; configuração oficial primeiro e peça separada testada a cada base se não bastar | Essencial | D-24, D-23 | Boot gravado em VM/hardware: sem log normal, Esc/menu funcionam, voltar versão alcançável, login sem texto técnico; firmware declarado como limite |
| RF-74 | **Defesa em camadas contra vírus:** programa de fora (baixado, `.deb`, `.exe`/`.msi`) nasce **isolado** no contêiner/caixa dele, sem enxergar a home oficial, sem poder de administrador e sem alterar kernel/bootloader/base lacrada; **desinstalar remove o contêiner e o vírus junto** sem resto; elevação só no momento certo em janela do sistema; **ponto de volta limpo** automático com volta em um clique sem perder o cofre; **atualização oficial rápida** sem segurar correção. Limite honesto: **impossível absoluto não existe**, isolamento não é antivírus | Essencial | D-28 | Instalar programa de teste malicioso simulado: não lê home oficial/outra caixa, não eleva, não altera base; desinstalar apaga contêiner inteiro; volta ao ponto limpo preserva cofre; correção oficial simulada entra sem esperar peça nossa |
| RF-75 | **Sem loja; pessoa comum confortável (critério central):** não existe loja/catálogo/servidor/curadoria nossos; quer programa .exe/.msi, a pessoa baixa da **fonte oficial** e instala por **dois cliques** no `.exe`/`.msi` (M8); quer programa Linux Debian, baixa da fonte oficial e instala por **dois cliques** no `.deb` (M7); sempre **isolado**, **sem palavra técnica**, sem terminal. M3 é só a seleção de fábrica dos pacotes oficiais | Essencial | D-29, D-05 | Roteiro com pessoa comum: instalar um `.exe` e um `.deb` de teste só com dois cliques, sem loja/terminal/jargão, ambos isolados e com ícone; inventário sem catálogo/servidor nosso |
| RF-76 | **Wine em Wayland direto por padrão; Xwayland automático:** todo programa .exe/.msi do M8 nasce em **Wayland direto**; na **primeira abertura**, o sistema detecta por trás se janela/tela/resposta funcionam e, se o programa exigir a ponte, troca sozinho para **Xwayland**, **guarda a escolha no contêiner da aplicação** e reusa nas próximas aberturas; após **atualização do Wine**, retesta e volta ao direto se passar. A pessoa comum **nunca vê nem escolhe** o caminho; lista honesta registra caminho provado, com testes de **tela, GPU e captura** | Essencial | D-31, D-16, D-22 | Programa de teste abre em Wayland direto; programa que exige ponte é detectado na primeira abertura e reabre em Xwayland sem pergunta; escolha consta do contêiner; após atualizar o Wine há reteste registrado; nenhum texto/tela para leigo menciona Wayland/Xwayland; lista honesta traz caminho e tela/GPU/captura por programa |
| RF-77 | **Porta do especialista — base é casca lacrada:** a base FreeBSD oficial é apenas a casca do sistema; **usuário comum não instala nada nela** (tudo roda isolado por cima: M3/M5, M7 Debian, M8 compatibilidade). Instalar na base só por **caminho técnico deliberado** de pessoa experiente, exigindo **ação humana consciente** que nenhum programa/vírus explora sozinho; antes, **mensagem clara** do sistema dizendo o que vai acontecer e o risco, com **cancelar visível**; **sem confirmação expressa, nada entra**. O que entrar é registrado, com ponto de volta antes | Essencial | D-32 | Roteiro comum: nenhuma instalação alcança a base; roteiro especialista: mensagem clara aparece, cancelar não altera nada, confirmar registra e cria ponto de volta; programa de teste não consegue disparar a porta sozinho |
| RF-65 | **Referência dos módulos em tudo:** todo arquivo de documentação traz, logo após o título, a legenda **M1–M8 com nome e link** de cada módulo; documentos principais (README, AGENTS, etapas, índice e cada circuito, manual, `src/`) trazem a **tabela completa** (código, nome, função em linguagem simples, pasta em `src/`, circuito); primeira citação de cada módulo vem **com o nome junto** | Essencial | D-20 | Conferidor reprova qualquer Markdown sem a referência; varredura de títulos/citações só com código (M solto) |

### 3.9 ZFS resiliente como grande diferencial (D-33/D39)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-78 | **ZFS ativo por padrão contra corrupção:** gravação transacional e integridade conferida; após desligamentos bruscos repetidos, acordar no último estado íntegro confirmado, sem reparo manual nem pergunta técnica; ponto de volta automático antes de atualização/mudança arriscada e volta ao estado limpo sem perder o cofre | Essencial | D-33 | Em VM, interromper energia repetidas vezes durante gravação/atualização e provar boot íntegro; corromper bloco de teste e provar detecção/aviso; voltar ao ponto limpo preservando arquivos do cofre |


```mermaid
flowchart LR
    G["Gravar"] --> N["Novo estado<br/>sem sobrescrever o bom"]
    N --> C{"Completou<br/>e conferiu?"}
    C -->|"sim"| A["Estado íntegro atual"]
    C -->|"energia caiu"| U["Último estado<br/>íntegro confirmado"]
    A --> P["Ponto de volta<br/>antes de risco"]
    P --> V["Voltar sem<br/>perder o cofre"]
```

### 3.10 Ambiente gráfico único e original (D-34/D40)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-79 | **Identidade visual única e original sobre o KDE oficial:** tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações nossos do zero, super agradáveis; **conceito visual aprovado pelo criador tela por tela antes de virar tema** e **captura real** comparada ao conceito aprovado **antes de publicar** | Essencial | D-34 | Conceito de login/área de trabalho/janelas/menu/ícones aprovado tela por tela; captura real de cada tela comparada ao conceito; inventário de artes com origem própria e licença das fontes; nenhum visual publicado sem veredito do criador |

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

### 3.11 Atualização automática total e Debian na instalação (D-36/D42)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-80 | **Atualização automática total sem senha e Debian pronta de fábrica:** base FreeBSD oficial, programas oficiais instalados e VM Debian atualizam sozinhos em ciclos separados, sem senha, clique ou reinício forçado; origem oficial verificada, ponto de volta, teste, volta atrás sozinha e aviso simples depois de falha. VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica, e o primeiro `.deb` não baixa a base | Essencial | D-36 | Em VM, publicar atualizações simuladas dos três ciclos sem pedir senha/clique; falha forçada volta sozinha; trabalho aberto não é interrompido; instalação nova abre o primeiro `.deb` sem baixar a base; tamanhos ISO/disco medidos |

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

### 3.12 Ícone discreto de atualização (D-37/D43)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-81 | **Ícone discreto de atualização:** durante a atualização automática, um único ícone ao lado do relógio; aviso de poucos segundos na parte inferior, bem escondido, sem roubar o foco nem interromper o trabalho; ícone desaparece ao terminar e clique opcional mostra só frase simples | Essencial | D-37 | Em VM, disparar atualização simulada digitando em outro programa: foco não muda, aviso some em segundos, ícone fica só durante e some ao fim; falha avisa depois sem travar |

```mermaid
flowchart LR
    A["Atualização automática<br/>começou (D42)"] --> I["Ícone ao lado<br/>do relógio"]
    A --> P["Aviso de poucos segundos<br/>parte inferior, escondido"]
    P --> S["Some sozinho<br/>sem roubar foco"]
    I --> T{"Terminou?"}
    T -->|"não"| I
    T -->|"sim"| F["Ícone desaparece<br/>trabalho intacto"]
```


### 3.13 Ícone discreto também na atualização da VM Debian (D-38/D44)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-82 | **Ícone discreto também na atualização da VM Debian:** sistema sabe quando a VM Debian precisa atualizar e acompanha o andamento por trás; pessoa vê o mesmo sinal único — um único ícone ao lado do relógio e aviso de poucos segundos na parte inferior, bem escondido, sem roubar o foco, palavra técnica ou ícone separado; ícone desaparece ao terminar | Essencial | D-38 | Em VM, simular correção comum, crítica e reconstrução Debian digitando em outro programa: sistema detecta/acompanha, foco não muda, um só ícone aparece durante e some ao fim; falha volta atrás e avisa depois em frase simples |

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

### 3.14 Debian enxuto na instalação, funcional e completo (D-39/D45)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RF-83 | **Debian enxuto na instalação, funcional e completo:** base Debian mínima oficial sem desktop já vem instalada e compactada (referência de cerca de 220–330 MiB, medida por entrega), compartilhada somente leitura entre contêineres, em disco virtual esparso sobre ZFS comprimido; dependências sob demanda uma vez só da fonte oficial; cache/logs limpos, descarte periódico, pontos de volta expirados e desinstalar devolvendo espaço; completo é acesso ao repositório, não tudo pré-instalado | Essencial | D-39 | Build mede mídia, base instalada e disco após instalação; primeiro `.deb` comum abre sem baixar a base; dois programas compartilham dependência uma vez só; desinstalar devolve espaço medido; variante menor só entra com boot/teste no bhyve; limite offline e de programa pesado declarados |
| RF-84 | **Cinco decisões da home isolada:** arrependimento de 30 dias com caixa lacrada; privilégios por programa como em celular (primeira vez pergunta, básico rede/som liberado, sensível microfone/câmera/área de transferência/pendrive/impressão só com permissão na hora, revogável, identificação pelo uso real barrado antes de passar); limite de espaço flexível com aviso de crescimento; pontos de volta da permanente dos últimos 30 dias; programa que não funciona na temporária ganha home permanente por tempo indefinido e, se nem assim, uso sem isolamento só com aviso simples, risco explicado, permissão expressa e cancelar visível | Essencial | D-40 | Fechar sem guardar e recuperar no dia 29, destruído após 30; primeira tentativa de microfone pergunta antes de passar e revogar vale; caixa cresce com aviso sem apagar antigo; voltar a ponto de 29 dias e expirar o de 31; programa incompatível com temporária roda na permanente; sem isolamento nunca sem permissão expressa registrada |
| RF-85 | **Pontos de volta pontuais:** ponto só antes de mudança real no sistema/home (atualização, instalação/desinstalação, configuração importante, sincronização relevante, sem isolamento, porta do especialista); ligar/desligar/entrar/abrir programa sem mudança não cria ponto nem duplicado; retenção de 30 dias com expiração automática | Essencial | D-41 | Ligar 7 dias sem mudança e nenhum ponto novo; atualizar cria um ponto antes; ponto de 31 dias expira e libera espaço medido |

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


## 4. Requisitos não funcionais (RNF)

| ID | Requisito | Prioridade | Origem | Critério de aceite |
|---|---|---|---|---|
| RNF-01 | **Simplicidade mensurável:** instalar, entrar, abrir programa, atualizar e sincronizar **sem terminal** | Essencial | D-05 | Roteiros RF-01/RF-11/RF-36/RF-33 executados sem terminal |
| RNF-02 | **Nenhum log visível** no uso normal; detalhe só com Esc ou ferramenta técnica | Essencial | D-05 | RF-07/RF-08 gravados em VM |
| RNF-03 | **Leve e limpo:** poucos programas, um de cada; nada “por via das dúvidas” | Essencial | D-07 | Inventário de pacotes da ISO revisado a cada release (RF-20) |
| RNF-04 | **Segurança por isolamento:** programa comprometido não alcança a home real nem a home de outro programa | Essencial | D-09 | Testes RF-29/RF-30 + tentativa de leitura cruzada entre programas |
| RNF-05 | **Privacidade:** nenhum dado da pessoa sai da máquina sem ação explícita dela | Essencial | D-09, D-13 | Revisão de serviços de rede da camada; lista do que conecta e por quê |
| RNF-06 | **Atualizável como fork suave, sem virar fork divergente:** camada/módulos separados e reaplicáveis sobre base nova; remendo excepcional mínimo e inventariado | Essencial | D-02, D-03, D-23 | RN-03/RN-12 testados a cada troca de base |
| RNF-19 | **Premissas conferidas nas fontes oficiais:** método de instalação/atualização da base, sessão gráfica e datas de suporte da base fixada são reconferidos no anúncio/relatório oficial a cada troca de base e registrados com fonte e data (`versoes.md`); premissa velha em documento é defeito | Essencial | D-22 | Conferência registrada por troca de base; conferidor reprova premissa velha conhecida; datas 15.2 até 30/09/2027 e série 15 até 31/12/2029 em `versoes.md` |
| RNF-07 | **Rollback real:** voltar atrás funciona, não é só promessa | Essencial | D-05 | RF-37 simulado e registrado |
| RNF-08 | **Honestidade:** toda promessa pública (Linux, hardware, telas) tem teste por trás | Essencial | D-04, D-14 | RF-27/RF-24/RF-44 conferidos contra evidências |
| RNF-09 | **Tamanho sob controle:** projeto 30–50 GB no disco de trabalho (147 GB livres medidos); repositório < 1 GB; ISO ≤ 2 GiB | Importante | D-10 | Medições registradas a cada release (RN-09) |
| RNF-10 | **Visual próprio e caprichado:** arte real, fonte suave, sem desenho quadrado por código; idêntico ao conceito aprovado | Importante | D-05, D-08 | Captura real comparada ao conceito antes de mostrar/publicar |
| RNF-11 | **Português claro e didático** em interface, manual e comentários de código | Importante | D-14 | Revisão de textos; glossário cobre os termos técnicos inevitáveis |
| RNF-12 | **Desempenho aceitável** em hardware comum suportado (abrir programa e navegar sem sofrimento) | Importante | D-05 | Roteiro de tempos em VM/hardware de referência, registrado por release |
| RNF-13 | **Acessibilidade e idiomas:** fonte legível/ampliável, contraste, nada só por cor, teclado nas telas principais; português claro de origem, textos traduzíveis, espanhol próximo idioma | Importante | D-05, D-21 | Conferência das telas principais com teclado e fonte ampliada |
| RNF-14 | **Rastreabilidade:** requisito → teste → evidência, sem requisito órfão | Importante | D-14 | Matriz requisito→teste atualizada a cada entrega |
| RNF-15 | **Leveza Linux mensurável:** base Debian **mínima** (só o essencial), **já vem junto na instalação, pronta de fábrica**, **compartilhada** entre contêineres (cada aplicação guarda só o que é dela), **dormindo e liberando memória** ao fechar o último programa, **compressão e base compartilhada (sem deduplicação padrão, D45)**, **limpeza automática** de cache/temporários e **desinstalar devolve o espaço inteiro** | Essencial | D-17 | Medir ISO com a base Debian pronta (maior), disco após instalação e após 1º `.deb` sem baixar a base, após 10 aplicações e após desinstalar; memória com base dormindo × acordada; números registrados por release |
| RNF-17 | **Menor poder sempre:** conta comum no dia a dia, elevação curta só para a ação aprovada, `root` sem login direto e programa isolado sem admin — segurança sem complicar o usuário comum | Essencial | D-18 | RF-59…RF-62 provados juntos; nenhuma sessão admin persistente; nenhum programa com canal de elevação |
| RNF-18 | **Qualidade provada, não declarada:** toda promessa pública tem teste/evidência registrados; limitação conhecida declarada; publicar só com portões verdes e rollback conhecido | Essencial | D-21 | `docs/governanca-e-qualidade/qualidade-e-testes.md` conferido a cada release |
| RNF-20 | **Sem suporte eterno por inércia:** divergência em relação à base é pequena, visível e decrescente; crescimento/espalhamento de remendos ou atraso de correção oficial é defeito que bloqueia release | Essencial | D-23 | Inventário por release compara remendos e tempo de integração da correção oficial |
| RNF-21 | **Vírus preso, sistema íntegro:** mesmo com instalação por usuário leigo, o estrago fica contido no contêiner do programa; sistema, cofre e outras caixas permanecem íntegros e removíveis/voltáveis sem ajuda técnica | Essencial | D-28 | RF-74 provado em conjunto; roteiro leigo desinstala e volta atrás sem terminal |
| RNF-22 | **Resiliência sem perder muito desempenho:** compressão leve, cache inteligente, verificação profunda em hora ociosa e desempenho medido/publicado por entrega; regressão perceptível bloqueia ou exige ajuste explicado | Essencial | D-33 | Medições repetíveis de boot, abertura de programa, gravação/leitura e atualização publicadas por entrega, comparadas à entrega anterior |
| RNF-23 | **Beleza acessível e leve:** identidade visual original super agradável sem custar desempenho perceptível; fonte legível/ampliável, contraste, nada só por cor, teclado nas telas principais e animações leves | Essencial | D-34 | Capturas reais com fonte ampliada/contraste/teclado conferidos; desempenho medido/publicado por entrega sem regressão perceptível |
| RNF-24 | **Debian pequeno sem deixar de ser completo:** incremento inicial da base na mídia na faixa de referência de cerca de 220–330 MiB compactados (medido por entrega, sem promessa de cabeça), sem desktop Debian, sem base duplicada por programa e sem deduplicação ZFS padrão; crescimento por programas/atualizações medido, limpo no seguro e declarado | Essencial | D-39 | Medições de mídia/base/disco por entrega; inventário sem desktop nem duplicação; teste de crescimento e limpeza com números publicados |
| RNF-16 | **Zero jargão para o super leigo:** telas de instalar/abrir/desinstalar programa Linux usam só palavras de gente; detalhe técnico só atrás da porta do usuário avançado | Essencial | D-17, D-05 | Revisão das telas RF-58 com lista de palavras proibidas; roteiro leigo sem ajuda técnica |

## 5. Requisitos inversos (RI) — o que **não** fazer nem prometer

| ID | O sistema **não** deve… | Origem | Como se verifica |
|---|---|---|---|
| RI-01 | …alterar kernel/bootloader por conveniência ou sem inventário; configuração, camada e módulo separado primeiro | D-06, D-23 | RN-01/RF-69: inventário completo e degrau registrado |
| RI-02 | …dar suporte eterno ao kernel, manter base paralela ou virar fork divergente disfarçado | D-02, D-03, D-23 | RN-02/RN-04/RNF-20; crescimento de remendo bloqueia e volta ao criador |
| RI-03 | …exigir terminal da pessoa comum para instalar, usar, atualizar ou sincronizar | D-05 | RNF-01 |
| RI-04 | …mostrar log de inicialização no uso normal | D-05 | RF-07 |
| RI-05 | …prometer “roda tudo de Linux” ou compatibilidade total | D-04 | RF-27: só entra na lista o que foi testado |
| RI-06 | …prometer hardware universal; fora do suportado, avisa | D-04, D-05 | RF-04/RF-24 |
| RI-07 | …encher o sistema de programas duplicados | D-07 | RF-15/RF-20/RNF-03 |
| RI-08 | …dar a qualquer programa acesso à home real por padrão, atalho ou “conveniência” | D-09 | RF-29/RF-30/RF-34 |
| RI-09 | …destruir home temporária sem oferecer sincronizar tudo/parte antes | D-09 | RF-33 |
| RI-18 | …copiar o sensível (documentos, fotos, senhas, chaves, histórico, arquivos pessoais) para a home isolada por padrão, ou fazer a cópia da estrutura virar atalho/espelho vivo da home principal | D-09 (ajuste de 27/12/2026) | RF-47 |
| RI-10 | …copiar arte, ícone, nome ou marca do sistema proprietário de terceiro (nem de terceiros) | D-05, D-11 | Revisão visual e de nomes antes de publicar |
| RI-11 | …usar nome com “BSD”, parecido com marca de terceiro, ou P33V3S como nome do sistema | D-11 | RN-05/RN-06 |
| RI-12 | …trocar o codinome **P33VOS** ou tratar candidato como nome oficial sem aprovação do criador e checagem formal de marca | D-35 | RN-06 |
| RI-13 | …ser vendido como produto | D-13 | RN-07 |
| RI-14 | …publicar nome/dado pessoal do criador fora da exceção aprovada | D-14 | RN-10 |
| RI-15 | …publicar arte/documento/ISO sem mostrar antes e ter aprovação; nem substituir arte existente | D-14 | RN-08; arte nova = arquivo novo |
| RI-16 | …colocar ISO dentro do repositório ou compactada como asset | D-10 | RN-08/RN-09 |
| RI-17 | …esconder limitação conhecida (Linux, hardware, tamanho) da documentação | D-04, D-14 | RF-44/RF-46 |
| RI-19 | …prometer esconder a tela inicial do firmware da máquina, ou logo animado desde o botão de ligar | Matriz de viabilidade (etapa 4, §14) | README/manual declaram a fronteira; RF-07 vale da abertura da camada em diante |
| RI-20 | …prometer Secure Boot de fábrica ou assinatura reconhecida sem caminho oficial pronto; nem vender SHA256 como assinatura de Secure Boot | Matriz de viabilidade (etapa 4, §14) | Guia de instalação/teste declara o limite e o passo a passo |
| RI-21 | …prometer atualização que nunca reinicia, nunca quebra, ou desempenho igual/melhor que sistema de terceiro em tudo | Matriz de viabilidade (etapa 4, §14) | RF-36/RF-37 (ponto de volta) e RNF-12 (só o medido) |
| RI-22 | …prometer rodar **todo** programa .exe/.msi, ou driver para hardware que a base oficial não suporta | Matriz de viabilidade (etapa 4, §14) | RF-55: fora da lista honesta, não anuncia; RF-04/RF-24 avisam antes |
| RI-23 | …distribuir sistema proprietário de terceiro, chave ou qualquer material do fabricante de terceiro, ou mostrar tela/erro do Wine para a pessoa comum | D-16 | RF-53/RF-56: inventário sem material do fabricante de terceiro; nenhuma tela menciona Wine |
| RI-25 | …rodar o dia a dia como administrador, elevar em silêncio ou de forma permanente, permitir login direto como `root`, dar poder admin a programa isolado, ou trazer empresa (regras/aprovação remota/cadastro central) para o escopo inicial | D-18 | RF-59…RF-63: elevação só no momento certo com frase simples; root recusado; programa sem admin; escopo inicial só usuário comum/família opcional |
| RI-26 | …declarar qualidade/profissionalismo sem prova, esconder risco conhecido, ou deixar decisão/requisito órfão sem circuito, módulo e teste | D-21 | Registro de riscos e rastreabilidade conferidos; conferidor verde |
| RI-27 | …prometer **sessão X11**, tratar `freebsd-update` como caminho principal, descrever pkgbase como “ainda em evolução”, ou anunciar programa X11 antigo ou .exe/.msi sem o teste de Wayland direto/Xwayland automático (tela/GPU/captura) na lista honesta | D-22 | RF-67/RF-68; varredura da documentação e conferidor sem premissa velha |
| RI-28 | …segurar correção de segurança oficial porque peça nossa quebrou, publicar base nova sem teste automático verde, ou manter remendo sem dono/teste/revisão/plano de saída | D-23 | RF-70/RNF-20: portão automático e inventário por release |
| RI-30 | …deixar VM/base Linux velha, sem suporte ou com correção crítica pendente esquecida, usar ISO/base de origem não verificada, ou refazer VM apagando contêiner/arquivo sem migração e ponto de volta | D-25 | RF-72: inventário de versão/suporte/correções, origem verificada e migração provada |
| RI-31 | …prometer outros formatos de pacote no desenho inicial, fingir instalação de pacote fora do desenho, ou complicar o fork suave mexendo no kernel antes da hora | D-27 | RF-73: outro formato de pacote de teste recebe explicação simples; inventário do fork sem remendo inicial de kernel |
| RI-29 | …prometer apagar a tela do firmware, esconder recuperação/voltar versão atrás do boot bonito, ou trocar o bootloader por fork divergente sem passar pelos degraus D-23 | D-24 | RF-71: Esc/menu/recuperação provados; guia declara firmware e Secure Boot |
| RI-32 | …prometer sistema **impossível de invadir**, antivírus milagroso ou proteção absoluta; rodar programa de fora solto/com admin/enxergando a home oficial; deixar resto ao desinstalar; ou segurar correção oficial | D-28 | RF-74/RNF-21: varredura de promessa absoluta; teste de contenção, remoção inteira e volta ao ponto limpo |
| RI-33 | …prometer ou construir **loja de instalação**, catálogo, servidor ou curadoria nossos; exigir conta/loja/terminal/palavra técnica para instalar programa .exe/.msi ou Linux Debian da fonte oficial | D-29 | RF-18/RF-75: inventário sem loja/catálogo/servidor nosso; roteiros .exe/.msi e Debian só com dois cliques |
| RI-34 | …colocar Xwayland como padrão do Wine, mostrar/pedir escolha Wayland/Xwayland à pessoa comum, esquecer a escolha fora do contêiner, não retestar após atualizar o Wine, ou anunciar programa sem caminho e testes de tela/GPU/captura na lista honesta | D-31 | RF-76: roteiro de primeira abertura/reabertura/atualização do Wine e lista honesta conferidos |
| RI-35 | …instalar na base/casca pelo caminho comum, esconder ou automatizar a porta do especialista, instalar sem mensagem clara com risco e cancelar visível, ou deixar programa/vírus disparar instalação na base sem ação humana consciente e confirmação expressa | D-32 | RF-77: roteiros comum/especialista/cancelar e teste de programa tentando disparar a porta |
| RI-36 | …prometer sistema incorruptível, snapshot como backup, recuperação de falha física sem cópia externa ou resiliência sem custo/medida de desempenho | D-33 | RF-78/RNF-22 e limites honestos no manual/README |
| RI-37 | …copiar arte, ícone, tema, nome ou marca de terceiro; declarar visual pronto sem conceito aprovado tela por tela e captura real; substituir arte existente; ou fazer ambiente gráfico próprio do zero assumindo suporte eterno | D-34 | RF-79/RNF-23: inventário de artes próprias, aprovação registrada e captura real antes de publicar |
| RI-38 | …pedir senha/clique para atualizar base, programas oficiais ou Debian; forçar reinício; atualizar de origem não verificada ou sem ponto de volta; dar poder de atualização a programa de fora; ou fazer o primeiro `.deb` baixar a base Debian que já devia vir instalada | D-36 | RF-80: roteiros dos três ciclos, falha forçada, origem recusada e instalação nova com primeiro `.deb` offline da base |
| RI-39 | …esconder a atualização a ponto de a pessoa não saber da lentidão, ou exagerar com janela no meio da tela, som, insistência, roubo de foco, botão obrigatório, senha ou pedido de ação por causa de atualização | D-37 | RF-81: roteiro com trabalho aberto, foco conferido e ícone presente só durante |
| RI-40 | …criar ícone/aviso separado para a VM Debian, mostrar palavra técnica ou nome de máquina virtual à pessoa comum, não saber/acompanhar a atualização Debian por trás, ou deixar o sinal visível depois de terminar | D-38 | RF-82: roteiros de correção comum/crítica/reconstrução com um só sinal, foco intacto e ícone só durante |
| RI-41 | …encher a mídia/disco com desktop Debian, ISO instaladora como se fosse a VM, base duplicada por programa, dependência “por precaução”, deduplicação ZFS padrão, ponto de volta eterno, ou prometer tamanho final/offline total sem medida e limite declarado | D-39 | RF-83/RNF-24: inventário e medições por entrega; boot/teste da variante; roteiro offline declarando o que falta |
| RI-42 | …destruir a caixa sem os 30 dias de arrependimento, deixar privilégio sensível passar em silêncio ou sem revogação, teto fixo que quebre programa legítimo, ponto de volta eterno, ou instalar sem isolamento sem aviso simples, permissão expressa e cancelar visível | D-40 | RF-84: testes de prazo, primeira tentativa, revogação, crescimento, expiração e permissão expressa |
| RI-43 | …criar ponto de volta por calendário, todo dia ou a cada vez que ligar o computador, duplicar ponto sem mudança, ou guardar ponto além de 30 dias enchendo o disco | D-41 | RF-85: roteiro de boots sem mudança, mudança real e expiração com espaço medido |
| RI-24 | …encher a ISO/disco com base Linux completas ou duplicadas por aplicação, manter base acordada sem programa aberto, ou mostrar jargão/código de erro ao usuário super leigo | D-17 | RNF-15/RNF-16: medições de disco/memória e revisão das telas RF-58 |

## 6. Casos de uso (resumo)

| ID | Caso de uso | Ator | Requisitos |
|---|---|---|---|
| CU-01 | Instalar o sistema em um PC | Pessoa usuária | RF-01…RF-05, RF-24, RF-67 |
| CU-02 | Ligar e entrar | Pessoa usuária | RF-07…RF-10, RF-68 |
| CU-03 | Ver detalhes da inicialização | Pessoa técnica/criador | RF-08 |
| CU-04 | Abrir arquivo com dois cliques | Pessoa usuária | RF-11, RF-12, RF-14…RF-17 |
| CU-05 | Conectar no Wi-Fi | Pessoa usuária | RF-21, RF-22 |
| CU-06 | Usar programa Linux da lista | Pessoa usuária | RF-25…RF-28, RF-48…RF-52, RF-58, RNF-15, RNF-16 |
| CU-07 | Fechar programa e decidir o que sincronizar | Pessoa usuária | RF-29…RF-35, RF-47 |
| CU-08 | Tornar a home de um programa permanente | Pessoa usuária | RF-32, RF-35 |
| CU-09 | Instalar programa por dois cliques da fonte oficial (sem loja) | Pessoa usuária | RF-18, RF-39, RF-40, RF-75 |
| CU-10 | Atualizar o sistema (e voltar atrás se quebrar) | Pessoa usuária | RF-19, RF-36…RF-38, RF-67 |
| CU-11 | Testar a ISO antes de publicar | Criador | RF-06, RF-45, RN-08 |
| CU-12 | Conferir o que funciona (Linux/hardware) | Pessoa usuária/criador | RF-24, RF-27, RF-46 |
| CU-13 | Usar programa .exe/.msi da lista (dois cliques no .exe/.msi, sem ver o Wine) | Pessoa usuária | RF-53…RF-57, RF-68, RF-76 (Wayland direto/Xwayland automático) |
| CU-14 | Aprovar ação de administrador com a senha, só naquele momento | Pessoa usuária | RF-59…RF-62, RNF-17, RI-25 |
| CU-15 | Usar conta de família com cofre próprio (opcional) | Família | RF-63 |
| CU-16 | Integrar base/correção oficial nova no fork suave | Mantenedor/criador | RN-12, RF-69, RF-70, RNF-20, RI-28 |
| CU-17 | Instalar sem querer um programa malicioso e removê-lo sem comprometer o sistema | Pessoa usuária | RF-74, RNF-21, RI-32 |
| CU-18 | Abrir programa .exe/.msi que exige a ponte, sem saber que ela existe | Pessoa usuária | RF-53…RF-57, RF-68, RF-76, RI-34 |
| CU-19 | Instalar algo na base pela porta do especialista, com aviso claro e confirmação expressa | Pessoa experiente | RF-77, RI-35 |
| CU-21 | Ver, aprovar tela por tela e usar o ambiente gráfico único e original | Criador/pessoa comum | RF-79, RNF-23 |
| CU-22 | Sistema se mantém atualizado sozinho e primeiro `.deb` abre sem baixar a base | Pessoa comum | RF-80, RI-38 |
| CU-23 | Perceber pelo ícone discreto que a lentidão é atualização e continuar trabalhando | Pessoa comum | RF-81, RI-39 |
| CU-24 | Perceber pelo mesmo ícone discreto que a atualização Debian está acontecendo e continuar trabalhando | Pessoa comum | RF-82, RI-40 |
| CU-25 | Instalar o sistema sem mídia gigante e abrir o primeiro `.deb` sem baixar a base Debian | Pessoa comum | RF-83, RNF-24, RI-41 |
| CU-26 | Usar programa isolado com privilégios perguntados, arrependimento e pontos de volta de 30 dias, e decidir sobre uso sem isolamento | Pessoa comum | RF-84, RI-42 |
| CU-27 | Ligar o computador todo dia sem encher o disco de pontos de volta, e voltar atrás quando uma mudança real der errado | Pessoa comum | RF-85, RI-43 |
| CU-20 | Energia cai várias vezes durante uso/atualização; sistema acorda íntegro e pessoa continua sem reparo técnico | Pessoa comum | RF-78, RNF-22 |

```mermaid
flowchart LR
    U["Pessoa usuária"] --> CU1["Instalar e entrar<br/>CU-01, CU-02"]
    U --> CU2["Usar com dois cliques<br/>CU-04…CU-09"]
    U --> CU3["Linux e programas .exe/.msi isolados<br/>CU-06, CU-13"]
    U --> CU4["Aprovar admin só<br/>no momento certo · CU-14"]
    F["Família opcional"] --> CU5["Conta com cofre próprio<br/>CU-15"]
    E["Empresa — futuro"] -.-> CU6["Regras e cadastro central<br/>fora do escopo inicial"]
```

## 7. Restrições e premissas

- **Base:** FreeBSD oficial **15.2-RELEASE amd64** (fixada em `versoes.md`),
  instalada/atualizada por **pkgbase**; suporte da 15.2 até **30/09/2027** e
  da série 15 até **31/12/2029** (D-22). Nomes de pacotes (ex. KDE Plasma
  6.8.4, sessão **Wayland**) conferidos nessa versão (etapa 2, §2.1/§2.2).
- **Disco de trabalho:** 147 GB livres medidos; projeto estimado 30–50 GB.
- **Publicação:** GitHub só trabalho próprio (< 1 GB); ISO de release
  ≤ 2 GiB, sem compactar — se a ISO com KDE passar disso, a etapa física
  resolve reduzindo a imagem (ex. baixar pacotes na instalação) ou com
  canal aprovado pelo criador, nunca compactando nem enfiando no repositório.
- **Hardware-alvo inicial:** PC comum amd64 com hardware da lista suportada;
  outros hardwares entram pela lista honesta, testados um a um.
- **Nome:** codinome forte **P33VOS** (RN-05/RN-06); nome oficial elegante em aberto.

## 8. Rastreabilidade (decisão → requisitos)

| Decisão | Requisitos |
|---|---|
| D-01/D-02 base oficial, sem suporte ao kernel | RN-01…RN-03, RF-37, RF-38, RNF-06, RI-01, RI-02 |
| D-03 degraus até fork | RN-04, RF-39, RI-02 |
| D-04 Linux de fábrica + lista honesta | RF-04, RF-24…RF-28, RF-46, RNF-08, RI-05, RI-06, RI-17 |
| D-05 simples para quem só quer usar | RF-01…RF-13, RF-19, RF-21…RF-23, RF-35, RF-36, RF-40, RNF-01, RNF-02, RI-03, RI-04 |
| D-06 sem mexer em bootloader/kernel | RN-01, RI-01 |
| D-07 limpo, um de cada | RF-10, RF-14…RF-20, RNF-03, RI-07 |
| D-08 KDE Plasma | RF-05, RF-09, RF-10, RF-15 |
| D-09 home isolada (+ ajuste de 27/12/2026: cópia da estrutura sem o sensível) | RF-29…RF-35, RF-47, RNF-04, RNF-05, RI-08, RI-09, RI-18 |
| D-10 disco/GitHub/ISO | RN-08, RN-09, RF-45, RNF-09, RI-16 |
| D-11/D-12 nome | RN-05, RN-06, RI-10…RI-12 |
| D-13 aprendizado, não vender | RN-07, RI-13 |
| D-14 documentação para leigo | RN-10, RF-06, RF-24, RF-41…RF-46, RNF-08, RNF-11, RNF-14, RI-14, RI-15, RI-17 |
| D-15 Linux invisível | RF-25…RF-28, RF-48…RF-52, RI-05 |
| D-16 Compatibilidade isolada | RF-53…RF-57, RI-22, RI-23 |
| D-17 leveza e fluxo super leigo | RF-58, RNF-15, RNF-16, RI-24 |
| D-18 contas e segurança, usuário comum primeiro | RF-59…RF-63, RNF-17, RI-25 |
| D-19 diagramas para tudo | RF-64 |
| D-20 referência dos módulos em tudo | RF-65 |
| D-21 governança e qualidade de grande empresa | RF-66, RNF-13, RNF-18, RI-26 |
| D-22 premissas oficiais: pkgbase principal + sessão Wayland | RN-11, RF-67, RF-68, RNF-19, RI-27 (e RF-38 atualizado) |
| D-25 ciclo de vida da base Linux | RF-48…RF-52, RF-72, RI-30, CU-16 |
| D-24 bootloader amigável | RF-07, RF-08, RF-71, RI-19, RI-29, CU-02, CU-03 |
| D-23/D-26 fork suave (sistema derivado) com suporte oficial | RN-01, RN-02, RN-04, RN-12, RF-69, RF-70, RNF-06, RNF-20, RI-01, RI-02, RI-28, CU-16 |

## 9. Fora de escopo desta etapa

Desenho de telas, escolha exata de pacotes/versões, desenho da home isolada
(dataset × jail por programa), estratégia final de tamanho da ISO e nome
definitivo são das etapas 4–7 (conceitual, lógico, físico, planejamento) —
sempre mostrando ao criador e só implementando depois do “pode”.
> D24/D27: requisitos RN-12/RF-69/RF-70/RNF-20/RI-28 registram o modelo de fork suave (sistema derivado).

> D26: nunca VM velha vulnerável esquecida.

| D-28 defesa em camadas contra vírus | RF-74, RNF-21, RI-32, CU-17 |
| D-29 sem loja; pessoa comum confortável | RF-18, RF-39, RF-75, RI-33, CU-09 |

> D30: defesa em camadas contra vírus — RF-74/RNF-21/RI-32/CU-17; impossível absoluto não existe, a promessa é vírus preso sem comprometer o sistema.

> D31: sem loja de instalação — RF-75/RI-33; critério central é o pessoa comum confortável instalando programa .exe/.msi ou Linux Debian por dois cliques da fonte oficial, isolado e sem palavra técnica.

> D38: porta do especialista — RF-77/RI-35/CU-19; base é casca lacrada, usuário comum não instala nela, sem confirmação expressa nada entra.
> D39: ZFS resiliente — RF-78/RNF-22/RI-36/CU-20; integridade conferida, desligamentos bruscos repetidos, ponto de volta e desempenho medido/publicado por entrega.

> D46: cinco decisões da home isolada — RF-84/RI-42/CU-26; 30 dias de arrependimento e de pontos de volta, privilégios como em celular revogáveis, limite flexível e sem isolamento só com permissão expressa.
> D45: Debian enxuto na instalação — RF-83/RNF-24/RI-41/CU-25; base mínima sem desktop, cerca de 220–330 MiB de referência, compartilhada somente leitura, disco esparso ZFS comprimido e dependências sob demanda.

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
