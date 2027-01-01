# Etapa 1 — Ideia e objetivo

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** a ideia, o objetivo e cada decisão do criador, na ordem em que nasceram.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Projeto:** sistema baseado em FreeBSD
> **Codinome forte:** **P33VOS** (família P33V3S, D41); **nome oficial elegante em aberto**, com checagem formal de marca antes de fechar.
> **Estado:** especificação publicada; nada implementado ainda.
> **Data das decisões registradas:** 24/12/2026.
> **Metodologia:** etapa 1 de 12 do P33V3S (ideia e objetivo).

---

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada (fork suave/sistema derivado colado no FreeBSD oficial, nunca fork divergente — D24/D27). A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador** | telas guiadas que instalam o sistema (base por **pkgbase**, caminho oficial recomendado) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](../circuitos/02-instalador.md) |
| **M3** | **Programas** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar tudo automaticamente pelo **pkgbase**, sem senha nem clique, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M5** | **Guardião** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](../circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE** | desktop limpo em **sessão Wayland** (login SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](../circuitos/06-linux.md) |
| **M8** | **Compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](../circuitos/08-compatibilidade.md) |


## 1. A ideia em uma frase

Criar um **sistema completo para o dia a dia**, simples para quem só quer usar, **usando o kernel e a base oficiais de outro
sistema — o FreeBSD — sem alterar esse kernel**, e colocando por cima apenas
a **nossa camada**: configuração, escolha de poucos programas, visual,
instalador gráfico, atualizações simples e proteções pensadas para leigo.

Em linguagem simples: não vamos reinventar o motor. Vamos usar um motor
pronto, mantido pelo fabricante, e construir a carroceria, o painel e a
experiência de uso.

## 2. Por que isso existe

1. **Aprender de verdade.** Este é um projeto de aprendizagem do P33V3S.
   O intuito é aprender — **não é criar produto para vender**.
2. **Popularizar uma base boa.** O FreeBSD é um sistema completo, estável e
   com licença permissiva, mas hoje ele é difícil para uma pessoa comum:
   instala em modo texto, mostra logs, exige terminal para configurar
   hardware, programas e compatibilidade. A ideia é remover esse atrito.
3. **Usar em casa no futuro.** O criador pretende, um dia, usar esse sistema
   no dia a dia. Por isso ele precisa ser simples de verdade, não só bonito
   em captura de tela.

## 3. Objetivo principal

Entregar, ao longo das etapas, um sistema que uma pessoa leiga consiga:

- **instalar** só com interface gráfica, no ritmo *próximo → próximo →
  concluir*, sem terminal e sem perguntas técnicas;
- **ligar** e ver uma abertura limpa, **sem nenhum log de inicialização
  visível** (quem quiser detalhes aperta **Esc**);
- **abrir programas com dois cliques**, como já está acostumada;
- **não precisar resolver hardware na mão** — vídeo, Wi-Fi, som e afins se
  resolvem sozinhos, dentro do que o hardware suportado permite;
- **atualizar de forma simples**, com poucos cliques e caminho de volta se
  algo der errado;
- **rodar programas Linux** com suporte configurado de fábrica, sem o
  sofrimento de configurar compatibilidade na mão;
- **usar poucos programas, bem escolhidos** — um de cada tipo — em um
  ambiente **KDE Plasma** limpo, em **sessão Wayland** (a única que o
  Plasma 6.8 dos pacotes oficiais entrega; D-22).

## 4. Objetivo de aprendizagem

Ao construir este sistema, o criador vai aprender, na prática e com
documentação didática:

- como uma distribuição/sistema derivado é montado sobre uma base oficial;
- a diferença entre **kernel**, **sistema base**, **pacotes** e **camada de
  experiência** — e por que não mexer no kernel muda tudo (suporte,
  atualização, risco);
- como funcionam, no FreeBSD, o carregador de boot (`loader`), os serviços
  (`rc.conf`), os pacotes (`pkg`), o ZFS (snapshots e ambientes de boot),
  as *jails*/contêineres e a compatibilidade binária com Linux
  (*Linuxulator*);
- como projetar para leigo: instalador gráfico, boot silencioso, programas de fábrica e instalação por dois cliques, atualizações e recuperação;
- como isolar a pasta pessoal (*home*) de cada programa, com sincronização
  e recuperação pela “porta oficial”;
- engenharia de verdade: requisitos com IDs e critérios de aceite,
  rastreabilidade, testes, versionamento, release testável e rollback.

Regra de ensino do projeto: **o código se documenta** — comentários didáticos
em português, passo a passo, explicando o que cada conjunto de comandos faz,
em que ordem e o que quebra se faltar um passo. E fora do código, um
**manual completo para leigo** (ver §9).

## 5. Decisões do criador (24/12/2026) — rastreáveis

Estas decisões são a fonte da verdade das etapas 1–3. Cada requisito da
etapa 3 aponta para uma ou mais decisões daqui.

| ID | Decisão |
|---|---|
| D-01 | Sistema **completo**, usando **kernel de outro sistema** (FreeBSD). |
| D-02 | **Não dar suporte ao kernel.** Manter o **suporte do fabricante**: FreeBSD oficial como base, nossa camada por cima. Atualizar = **trocar a base** oficial e reaplicar nossas peças. **Ajuste D-23/D-26:** fork suave colado no oficial; remendo só mínimo isolado quando inevitável, nunca fork divergente. |
| D-03 | Recurso novo pode vir **nativo em degraus**, nesta ordem: (1) camada; (2) módulo separado nas portas oficiais; (3) pacote oficial/contribuir ao fabricante; (4) remendo mínimo isolado inevitável (D-23). **Fork divergente proibido.** |
| D-04 | **Suporte Linux configurado de fábrica**, com **lista honesta de compatibilidade**. Motivo vivido: o criador sofreu tentando usar um navegador de terceiro; não foi simples. Não prometer o que não funciona. **Caminho atualizado em 2026-12-28 (D-15): VM invisível Debian + contêiner por aplicação; Linuxulator só complementar.** |
| D-05 | **Tão simples para quem só quer usar:** nenhum log de inicialização visível (**Esc** mostra detalhes); **dois cliques abre**; instalador **só interface gráfica**, próximo/próximo/concluir; atualização simples; **hardware se resolve sozinho**. |
| D-06 | **Fork suave de bootloader/kernel, sem virar fork divergente** — configuração, nossa camada e módulos separados nas portas oficiais; remendo só pela exceção mínima isolada de D-23. |
| D-07 | **Bem limpo, poucos programas selecionados — um de cada:** navegador; arquivos/fotos/música/vídeo do KDE; documentos; PDF; atualizações/configurações — **sem loja** (D-29). |
| D-08 | Ambiente gráfico: **KDE Plasma**, em **sessão Wayland desde o nascimento** (ajuste de 2026-12-29, D-22: Plasma 6.8 é só Wayland). |
| D-09 | **Home isolada por programa:** temporária por padrão, permanente opcional; isolamento **nos dois sentidos**; **sincronizar tudo ou parte antes de destruir**; recuperação **pela porta oficial** (nunca por atalho que fure o isolamento). **Ajuste de 27/12/2026:** a home isolada nasce como **cópia da estrutura da home principal** (pastas, configurações comuns, fontes, tema, idioma) **sem compartilhar o sensível** — documentos, fotos, senhas, chaves, histórico e arquivos pessoais nunca copiam por padrão, por lista segura de fábrica ajustável pelo usuário; escrita fica na cópia até a sincronização aprovada. |
| D-10 | **Disco cabe:** 147 GB livres medidos no ambiente de trabalho; projeto estimado em 30–50 GB. No GitHub vai **só o trabalho próprio (< 1 GB)**; a ISO da release tem **limite de 2 GiB por arquivo** a resolver na etapa física/publicação (imagem menor, baixar pacotes na instalação ou outro canal aprovado — decisão futura; ISO sempre sem compactar, como asset da release). |
| D-11 | **Critérios do nome:** amigável para pessoa comum; curto; super comercial; bonito de falar, pronunciar e ver escrito; inglês ou letras e números estilo código; **“OS” integrado** ao nome; **sem “BSD”** no nome; **sem semelhança com marca de terceiro**; significado em uma frase ligando facilidade e isolamento. |
| D-12 | **Codinome histórico: P4UOS** (*Private for you OS*), escolhido pelo criador em 2026-12-28 após checagem de colisão. Declarado provisório em 2026-12-29 (D37) e substituído como codinome por **P33VOS** em 2026-12-31 (D41/D-35); nome oficial elegante em aberto. |
| D-13 | **Aprendizado, não vender.** Aprendizado pessoal do criador e público para quem quiser aproveitar. |
| D-14 | **Documentação completa para leigo:** manual fora do código, **mapa de pastas/arquivos**, código comentado passo a passo, **telas no README**, **login/senha de teste** (demonstração) no README, **limitações e requisitos** também no README. |
| D-15 | **Linux por máquina virtual invisível (2026-12-28):** em vez de depender só do Linuxulator, uma base compartilhada — **Debian para `.deb`** — dormindo até ser chamada, **cada aplicação em contêiner isolado** dentro da base. Dois cliques no pacote instala tudo sozinho (dependências e ambiente de execução dentro do contêiner), cria ícone, **sem loja** (D-29); desinstalar = remover o contêiner perguntando guardar arquivos. **Terminais específicos** para usuário avançado (FreeBSD, Debian e contêiner) atrás de confirmação, sem alcançar a home oficial, com ponto de volta. |
| D-16 | **Compatibilidade isolada (2026-12-28):** dois cliques num `.exe`/`.msi` instala isolado no contêiner da aplicação e cria ícone, com o **Wine escondido na camada e configurado de fábrica** — a pessoa comum nunca vê tela, nome ou erro dele; se não funcionar, mensagem simples antes. **Lista honesta** obrigatória. **VM de sistema proprietário de terceiro só com licença do próprio usuário; nunca distribuir sistema proprietário de terceiro nem material do fabricante dele.** Terminal avançado atrás de confirmação, sem alcançar a home oficial, com ponto de volta. |
| D-17 | **Leveza e fluxo super leigo (2026-12-28):** base Debian **mínima**, já na instalação pronta de fábrica (entrega superada/atualizada por D42), **compartilhada** entre contêineres, dormindo e **liberando memória**, com **compressão e base compartilhada (sem deduplicação padrão, D45)**, **limpeza automática** e desinstalar **devolvendo o espaço**. Para quem não sabe nada de informática: dois cliques no `.deb` abre janela simples com nome/desenho do programa e botão grande **Instalar**, barra com frases de gente, **Pronto!**/**Abrir agora** e ícone; **nenhuma palavra técnica**, erro em linguagem simples. |
| D-18 | **Contas e segurança — usuário comum primeiro (2026-12-28):** foco inicial no **usuário comum**. Uma **conta só** criada na instalação, **comum no dia a dia**; poder de administrador só com **senha no momento certo**, em janela do sistema com **frase simples**, e o poder **acaba ao terminar a ação**. **`root` trancado, sem login direto**; **programa isolado sem poder admin** e sem pedir senha. **Família opcional** com contas/cofres separados, só a designada aprova administrador. **Empresa registrada só como futuro** (contas, regras, aprovação remota, cadastro central, suporte registrado), fora do escopo inicial. |
| D-19 | **Diagramas para tudo (2026-12-28):** entender vendo — fluxogramas, casos de uso, contexto C4, sequência e estados em **Mermaid versionado** em toda a documentação, cada diagrama respondendo uma pergunta real, **sem desenho decorativo sem sentido** e atualizado junto com o texto. |
| D-20 | **Referência dos módulos em tudo (2026-12-28):** M1, M2 … M8 nunca sem referência — legenda com nome e link de cada módulo logo após o título de **todo arquivo de documentação**, tabela completa (código, nome, função simples, `src/`, circuito) nos documentos principais e primeira citação sempre com o nome junto (ex.: M5 — Guardião), para entender sem caçar o que é cada M. |
| D-21 | **Super profissional e super completo (2026-12-28):** padrão de grande empresa em todo o projeto — governança e qualidade em `docs/governanca-e-qualidade/` (riscos com dono/resposta, pirâmide de testes e portões, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção, versionamento/releases/rollback, rastreabilidade decisão → requisito → circuito → módulo → prova), coerência total entre etapas/circuitos/requisitos/módulos, nada inventado e limites honestos. |
| D-22 | **Premissas conferidas nas fontes oficiais (2026-12-29):** o **pkgbase** (sistema base empacotado) é o **método de instalação recomendado** do FreeBSD 15.2 — **M2 — Instalador** e **M4 — Atualizador** nascem com pkgbase como caminho principal (base e programas pelo mesmo gerenciador, ponto de volta ZFS antes) e `freebsd-update` só como transição. O **KDE Plasma 6.8 é exclusivo Wayland** (6.7 foi o último com sessão X11; ports em 6.8.4 desde 01/12/2026) — **M6 — Perfil KDE** nasce em sessão Wayland, login **SDDM sob KWin Wayland**, e **M8 — Compatibilidade isolada**/programas X11 rodam via **Xwayland** com teste na lista honesta; nunca prometer sessão X11. Base 15.2 com suporte até **30/09/2027**, série 15 até **31/12/2029**. Fontes oficiais na etapa 2 (§2.1/§2.2). |
| D-23 | **Fork suave (sistema derivado) com suporte do FreeBSD oficial (2026-12-29):** identidade e mudanças complexas próprias em fork suave, nunca fork divergente nem suporte eterno. Ordem: camada **M1 — Configuração** a **M8 — Compatibilidade isolada** → módulo separado nas portas oficiais do kernel → pacote oficial/contribuição ao fabricante → remendo mínimo isolado só quando inevitável, inventariado com dono, teste, revisão e plano de saída. Correção oficial chega trocando a base, reaplicando as peças e passando em teste automático; publicar só verde. Detalhe em `docs/arquitetura/modelo-sistema-proprio.md`. |
| D-24 | **Bootloader amigável (2026-12-29):** cara nossa sobre o bootloader oficial — logo animada, silencioso, **Esc** com detalhes e menu simples (Continuar, Ver detalhes, Voltar à versão anterior, Desligar), teclado e passagem limpa ao login. Firmware pode aparecer antes, limite declarado. Configuração oficial primeiro; peça separada testada se não bastar; remendo só pela exceção D-23. |
| D-25 | **Ciclo de vida da base Linux (2026-12-29):** VM criada com ISO/base correta Debian de origem oficial verificada; monitoramento de nova versão e correção crítica; reconstrução segura com ponto de volta quando atualizar no lugar não bastar; contêineres preservados/migrados; aviso simples; nunca VM velha vulnerável esquecida. |
| D-26 | **Nome do modelo: fork suave (sistema derivado) (2026-12-29):** o desenho de D-23 passa a se chamar **fork suave (sistema derivado) com suporte do FreeBSD oficial mantido** — cópia nossa colada na base oficial, correções/versões do fabricante trazidas para dentro, peças reaplicadas e testadas, mudanças pequenas separadas e documentadas, contribuir de volta e nunca afastar até virar suporte eterno. Muda o nome, não o desenho. |
| D-27 | **Fork suave simples + só Debian (2026-12-29):** o fork suave nasce simples de implementar — cópia nossa colada na base oficial, poucas peças separadas, sem mexer no kernel no começo; atualização oficial reaplica/testa/publica só verde. VM Linux **só com Debian** (base mínima oficial verificada, contêiner por programa `.deb`, dorme sem uso, reconstrução crítica com ponto de volta); **outros formatos de pacote fora do desenho inicial, sem promessa**. |
| D-28 | **Defesa em camadas contra vírus (2026-12-29):** mesmo que o usuário leigo instale um vírus, ele nasce **preso na caixa isolada**, sem home oficial, sem admin e sem tocar no sistema; base lacrada, desinstalar remove o contêiner e o vírus junto, elevação só no momento certo, ponto de volta limpo e atualização oficial rápida. **Impossível absoluto não existe**: a promessa é vírus preso sem comprometer o sistema, não antivírus milagroso. |
| D-29 | **Sem loja de instalação; pessoa comum confortável (2026-12-29):** o criador não terá tempo de manter loja, então **não há loja, catálogo, servidor nem curadoria nossos**. Vêm poucos programas selecionados de fábrica dos pacotes oficiais. **Critério central:** quem só quer usar se sente confortável — quer um programa .exe/.msi, baixa da fonte oficial e instala por dois cliques no `.exe`/`.msi`; quer algo do Linux Debian, baixa da fonte oficial e instala por dois cliques no `.deb`; sempre isolado, sem palavra técnica. |
| D-30 | **Projeto conceitual refeito como centro (2026-12-29):** etapa 4 reestruturada sem duplicações, casos de uso coerentes e rastreabilidade; etapas 5–7, circuitos, governança, manual e README derivam dela sem reinterpretar (D32 no AGENTS). |
| D-31 | **Wine em Wayland direto por padrão; Xwayland automático (2026-12-29):** programa .exe/.msi nasce em **Wayland direto**; Xwayland é só reserva quando o programa exigir, com **detecção automática na primeira abertura**, **escolha guardada no contêiner**, **reteste após atualização do Wine** e pessoa comum nunca vendo nem escolhendo o caminho. Lista honesta registra caminho provado e testes de tela/GPU/captura. |
| D-32 | **Porta do especialista: base é casca lacrada (2026-12-29):** a base FreeBSD oficial é só a **casca lacrada** do sistema; **usuário comum não instala nada nela** (tudo isolado por cima), e pessoa experiente só instala na base por **caminho técnico deliberado**, com **ação humana consciente** que nenhum programa/vírus explora sozinho, **mensagem clara com risco e cancelar visível** antes e **confirmação expressa** — sem ela, nada entra (D38). |
| D-33 | **ZFS resiliente como grande diferencial (2026-12-29):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida. (D39). |
| D-34 | **Ambiente gráfico único e original (2026-12-29, D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23). (D40). |
| D-35 | **P33VOS é o codinome forte; nome oficial elegante em aberto (2026-12-31, D41):** P33VOS substitui P4UOS como codinome atual/edição da família P33V3S; nome oficial será elegante, bonito, comercial e digno de distribuição, escolhido pelo criador com checagem formal de marca antes de fechar. P33VOS não é nome oficial comercial. Repositório renomeado para `p33v3s-dev/p33vos` em 2026-12-31 por ordem do criador. |
| D-36 | **Atualização automática total sem senha; Debian já na instalação (2026-12-31, D42/RF-80):** **Atualização automática total e Debian já na instalação (D42/RF-80):** tudo atualiza **sozinho, sem senha, sem forçar e sem a pessoa precisar ver ou clicar** — **base FreeBSD oficial**, **programas oficiais instalados** e **VM Debian** — em **ciclos separados**, só de origem oficial verificada, com **ponto de volta** antes, teste e **falha voltando sozinha** com aviso simples depois. Quem executa é serviço do sistema com poder estreito e registrado, nunca programa de fora nem elevação aberta; reinício nunca é forçado no meio do trabalho — quando a troca exigir boot, ela é preparada e confirmada na próxima entrada natural. A **VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica**, para o primeiro `.deb` não esperar baixar; o incremento inicial é enxuto (cerca de 220–330 MiB de referência, D45) e medido por entrega. Se a Debian instalada estiver atrás de correção crítica, ela atualiza automaticamente em segundo plano e uso novo inseguro é barrado com frase simples até ficar segura. |
| D-37 | **Ícone discreto de atualização (2026-12-31, D43/RF-81):** **Ícone discreto de atualização (D43/RF-81):** durante a atualização automática (D42), aparece **um único ícone ao lado do relógio** na barra, para a pessoa saber que eventual lentidão de rede ou desempenho vem da atualização — sem precisar abrir nada nem fazer nada. Ao começar, um **aviso rápido de poucos segundos** surge na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco**, sem botão obrigatório e sem interromper o trabalho; ele some sozinho. O ícone fica só enquanto atualiza e **desaparece ao terminar**; clicar nele é opcional e mostra só frase simples do estado, nunca palavra técnica, senha ou pedido de ação. Falha continua avisada depois, em frase simples, sem travar o uso (D42). Nada de janela no meio da tela, som ou insistência: ciência discreta, trabalho intacto. |
| D-38 | **Ícone discreto também na atualização da VM Debian (2026-12-31, D44/RF-82):** **Ícone discreto também na atualização da VM Debian (D44/RF-82):** o sistema sabe, por trás, quando a **VM Debian** precisa atualizar — nova versão, correção comum ou crítica e fim de suporte — e **acompanha o andamento** da atualização automática dela (D42) sem a pessoa precisar ver, clicar ou pôr senha. Para a pessoa, é **o mesmo sinal único** de qualquer atualização: **um único ícone ao lado do relógio** enquanto atualiza e **aviso rápido de poucos segundos** na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco** nem interromper o trabalho; o ícone **desaparece ao terminar**. Nunca ícone separado, palavra técnica, nome de máquina virtual, senha ou pedido de ação: a pessoa só sabe que eventual lentidão de rede ou desempenho vem de uma atualização. Falha ou reconstrução volta atrás sozinha e avisa depois em frase simples, sem travar o uso. |
| D-39 | **Debian enxuto na instalação, funcional e completo (2026-12-31, D45/RF-83):** **Debian enxuto na instalação, funcional e completo (D45/RF-83):** a VM Debian já vem junto na instalação (D42), mas **não é a ISO instaladora gigante do Debian** — é uma **base Debian mínima oficial, sem desktop**, já instalada e compactada. “Completo” significa base oficial com kernel, rede, segurança, `apt/dpkg` e acesso a todo o repositório Debian; **não** significa tudo pré-instalado. Referência medida na listagem das imagens cloud oficiais do Debian 13 amd64 datada de 2026-12-17: `genericcloud` em **217,88 MiB** (`tar.xz`) e `generic` em **307,40 MiB** (`tar.xz`) — ou seja, incremento inicial realista de **cerca de 220–330 MiB** na mídia, antes de otimização própria, sempre medido e publicado por entrega, nunca prometido de cabeça. A variante `generic` é o ponto de partida seguro por compatibilidade; `genericcloud`, menor, só entra se bootar e passar nos testes no bhyve. A base nasce **compartilhada e somente leitura** para todos os contêineres `.deb`, transportada compactada (por exemplo `tar.xz`, SquashFS ou EROFS, a provar na etapa física) e instalada em **disco virtual esparso sobre ZFS comprimido** (LZ4 por desempenho; zstd baixo/médio só se espaço mandar e o custo for medido): a VM enxerga espaço confortável, mas o disco só ocupa o que foi gravado. Cada programa guarda só a camada dele; **dependências entram sob demanda**, uma vez só e compartilhadas, da fonte oficial Debian, sem recomendações por padrão e com exceções testadas por programa quando uma recomendação for necessária à função. Cache de pacotes, logs e temporários são limpos automaticamente, descarte/`fstrim` periódico devolve blocos ao ZFS, pontos de volta de atualização expiram depois da prova e desinstalar devolve o espaço do contêiner. **Deduplicação ZFS não é padrão**: base compartilhada, clones e snapshots resolvem sem cobrar RAM/CPU da deduplicação. Limites honestos: programa pesado continua ocupando o espaço real das bibliotecas dele; dependência ainda não incluída precisa de internet na primeira instalação; incluir de fábrica um conjunto comum de bibliotecas gráficas/multimídia reduz esse risco ao preço de mídia um pouco maior; espaço inicial pequeno não garante espaço final — uso real é medido, limpo sozinho no que for seguro e mostrado em linguagem simples, com detalhe para suporte. Fontes conferidas em 2026-12-31: [listagem das imagens cloud do Debian 13](https://mirrors.ustc.edu.cn/debian-cdimage/cloud/trixie/latest), [wiki oficial de imagens cloud do Debian](https://wiki.debian.org/Cloud), [listagem oficial da mídia de instalação](https://cdimage.debian.org/mirror/cdimage/release/current/amd64/iso-cd/), [manual do apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) e [compressão no OpenZFS](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Data%20Storage/Compression.html). Nada implementado ainda. |

> Observação de privacidade: documentos públicos falam apenas “o criador”,
> sem nome pessoal. A única exceção aprovada no P33V3S é o copyright da
> LICENSE, quando e se o projeto for publicado.

## 6. Para quem é (e para quem não é)

**É para:** pessoa comum que usa o computador para navegar, ver fotos,
ouvir música, assistir a vídeo, abrir documentos e PDF — e que hoje só
só quer usar o computador. Ela não deve precisar saber o que é kernel, terminal,
pacote ou driver.

**Não é, neste projeto:**

- um sistema para servidor (o FreeBSD já faz isso muito bem sozinho);
- um sistema para especialista que quer montar tudo na mão;
- uma cópia de sistema de terceiro: a **facilidade** é a referência, não as artes,
  ícones, marcas ou nomes de terceiros;
- um produto comercial (D-13).

## 7. Como o sistema se organiza (visão de leigo)

Pense em camadas, como um bolo:

1. **Base oficial FreeBSD do fork suave** — kernel + sistema base do fabricante,
   instalada e atualizada por **pkgbase** (base empacotada, método
   recomendado do fabricante na 15.2; D-22). É quem recebe correções e
   suporte do fabricante (D-02) — 15.2 até 30/09/2027, série 15 até 31/12/2029.
2. **Pacotes oficiais** — KDE Plasma (sessão **Wayland**, D-22) e os poucos
   programas escolhidos, instalados pelo mesmo gerenciador oficial `pkg`
   (D-07, D-08).
3. **Nossa camada** — configurações prontas (bootloader amigável, VM Linux invisível
   ligado, hardware detectado), instalador gráfico, programas de fábrica/atualizações simples, sem loja, home isolada por programa e o visual próprio.
4. **Dados da pessoa** — documentos e a home (isolada por programa, D-09),
   separados do sistema para atualizar/trocar a base sem perder nada.

Se a base oficial lançar uma versão nova, a atualização troca a base e
reaplica a nossa camada — em vez de manter um kernel remendado por nós.

```mermaid
flowchart TB
    U["Pessoa comum<br/>só quer usar"] --> P["P33VOS<br/>nossa camada simples e privada"]
    P --> F["FreeBSD oficial, em fork suave<br/>suporte do fabricante"]
    P --> H[("Home oficial — cofre")]
    P --> I[("Cada programa isolado<br/>sem admin")]
    CR["O criador<br/>aprova e testa"] --> P
```

## 8. Não-objetivos (o que deliberadamente não faremos)

- **Não** escrever nem manter kernel próprio neste projeto (isso é o 4UOS,
  projeto separado, do zero).
- **Não** fazer fork divergente do FreeBSD nem manter kernel/base próprios
  em paralelo (D-03/D-23).
- **Não** espalhar remendo no bootloader/kernel: configuração, camada e
  módulo separado primeiro; exceção mínima isolada só quando inevitável.
- **Não** encher o sistema de programas: um de cada tipo (D-07).
- **Não** prometer compatibilidade Linux total nem hardware universal:
  lista honesta do que funciona (D-04) e do hardware suportado.
- **Não** usar nome com “BSD”, nem parecido com marca de terceiro, nem P33V3S (D-11).
- **Não** vender (D-13).
- **Não** prometer sessão X11 nem tratar `freebsd-update` como caminho
  principal: sessão é Wayland e base é pkgbase (D-22).
- **Não** começar por empresa: contas/regras/aprovação remota/cadastro
  central são futuro registrado (D-18); o escopo inicial é o usuário comum
  com uma conta só, comum no dia a dia.
- **Não** publicar nada sem mostrar antes e ter aprovação do criador.

## 9. Documentação que faz parte do objetivo (D-14)

Não é “extra”: é parte da entrega.

- Manual completo para leigo: visão geral, como usar, como instalar, como
  gerar/testar a ISO, arquitetura a fundo, guia do código-fonte, glossário,
  problemas comuns, limitações/escopo e requisitos (funcionais, não
  funcionais e inversos).
- **Mapa completo do projeto:** cada pasta e cada arquivo documentados (o
  que é, para que serve, quem gera, se pode editar à mão), com README nas
  pastas principais e conferência de cobertura total.
- Código comentado em português, passo a passo.
- README com **todas as telas**, **login/senha de demonstração**, o que o
  sistema faz, o que **não** foi projetado para fazer, limitações e
  apontamentos para o manual e para a documentação do código.

## 10. Restrições conhecidas desde já

- **Espaço:** 147 GB livres medidos; projeto de 30–50 GB cabe com folga
  (D-10). GitHub só com trabalho próprio (< 1 GB); ISO de release limitada
  a 2 GiB por arquivo — resolver antes da primeira release.
- **Hardware:** nem todo Wi-Fi/GPU funciona no FreeBSD. Isso limita a
  promessa “hardware se resolve sozinho” ao hardware suportado — detalhe e
  riscos na etapa 2.
- **Linux:** a compatibilidade é oficial, mas incompleta por natureza
  (D-04). Programas concretos entram na lista honesta, testados um a um.
- **Nome:** codinome forte **P33VOS** (D-35/D41); nome oficial elegante em aberto.

## 11. Como saberemos que deu certo (sinais de sucesso)

- Uma pessoa leiga instala sem ajuda, só clicando em “próximo”, criando
  uma conta só e usando o dia a dia sem poder de administrador aberto.
- Ao ligar, ela vê abertura limpa e login — nenhum log — e o Esc mostra os
  detalhes quando alguém técnico precisa.
- Os poucos programas abrem com dois cliques e fazem o básico bem feito.
- Um programa Linux da lista honesta abre de fábrica, sem configurar nada.
- Atualizar é automático, sem senha nem clique; se der errado, volta atrás sozinho.
- Fechar um programa não vaza nem perde dados: a home isolada sincroniza o
  que a pessoa escolheu e o resto é destruído com segurança.
- O criador consegue **explicar de volta** como cada parte funciona — se
  não dá para explicar, ainda não aprendeu (retrospectiva, etapa 12).

## 12. Próximos passos da metodologia

- **Etapa 2 — Pesquisa** (`etapa-02-pesquisa.md`): evidências em fontes
  oficiais do FreeBSD, viabilidade, riscos e alternativas descartadas.
- **Etapa 3 — Requisitos** (`etapa-03-requisitos.md`): RF/RNF/inversos com
  IDs, critérios de aceite e rastreabilidade para D-01…D-22.
- Depois, só com aprovação: projeto conceitual (com imagem conceitual e
  diagramas de caso de uso), lógico, físico, planejamento — e só então
  implementação.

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
