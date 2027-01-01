# Etapa 2 — Pesquisa com evidência

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o que as fontes oficiais dizem hoje, para o desenho não nascer desatualizado.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Projeto:** **P33VOS** (codinome forte da família P33V3S), sistema baseado em FreeBSD;
> nome fechado pelo criador em 2026-12-28.
> **Estado:** especificação publicada; nada implementado ainda.
> **Decisões de referência:** D-01…D-14 da etapa 1 (24/12/2026), com
> atualizações registradas de 2026-12-28 (Linux e programas .exe/.msi, leveza, contas do
> usuário comum D-18 e diagramas para tudo D-19) e a **conferência de
> premissas de 2026-12-29 (D-22)**: pkgbase caminho principal e sessão
> Wayland, contra as fontes oficiais citadas em §2.1/§2.2.
> **Método:** fontes oficiais do FreeBSD primeiro (Handbook, páginas de
> manual, árvore de documentação). Onde a busca só devolveu cópia arquivada
> de versão antiga do Handbook, isso está dito — antes de implementar,
> conferir o capítulo atual no portal oficial.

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


## 1. Pergunta da pesquisa

É viável montar um sistema completo e simples para leigo **sem tocar no
kernel nem no bootloader do FreeBSD**, só com configuração oficial, pacotes
oficiais e uma camada nossa por cima (D-02, D-06)? E onde estão os limites
reais: hardware, programas Linux, tamanho da ISO?

**Resposta curta:** sim, é viável — cada peça de que precisamos já existe
oficialmente (KDE Plasma por pacote em **sessão Wayland**, boot silencioso
por configuração, Linuxulator oficial, ZFS com snapshots/ambientes de boot,
jails/contêineres, `pkg` — inclusive a própria base por **pkgbase**, o
método recomendado do fabricante na 15.2; D-22). Os limites também são reais e precisam de lista honesta: Wi-Fi/GPU
nem sempre têm driver, compatibilidade Linux é parcial por natureza, e uma
ISO com KDE não cabe em 2 GiB sem estratégia.

## 2. Evidências por tema

### 2.1 Base oficial do fork suave e atualização trocando a base (D-01, D-02)

- O FreeBSD é um sistema completo (kernel + base) mantido pelo projeto
  FreeBSD; a documentação oficial cobre instalação, uso diário e atualização
  das versões suportadas. Portal oficial do Handbook:
  <https://docs.freebsd.org/en/books/handbook/book/>
- A licença preferida do projeto é BSD de 2 cláusulas, feita para permitir
  produtos derivados sem obrigações adicionais — ou seja, construir uma
  camada/distribuição por cima é o uso previsto, não um desvio. Política de
  licenciamento oficial: <https://docs.freebsd.org/en/articles/license-guide/>
  (componentes como ZFS/DTrace são CDDL, aceitos em casos definidos — manter
  os avisos de licença ao redistribuir).
- **Conferência de premissa (2026-12-29, D-22) — pkgbase é o caminho
  principal:** o anúncio oficial do **FreeBSD 15.2-RELEASE** (15/12/2026, a
  base já fixada no projeto) diz que o **sistema base empacotado
  (“pkgbase”) é agora o método de instalação recomendado**. Ou seja: a base
  deixou de ser “ainda em evolução” — instalar e atualizar a base pelo
  mesmo gerenciador de pacotes (`pkg`) que instala os programas é o caminho
  que o próprio fabricante recomenda. Fonte oficial:
  <https://lists.freebsd.org/archives/freebsd-announce/2026-December/000375.html>
  A 15.2 tem suporte até **30/09/2027** e a série 15 até **31/12/2029**
  (registrado em `versoes.md`).
- O caminho antigo continua existindo como **transição**: `freebsd-update`
  (base em conjuntos de distribuição; pode criar ambiente de boot ao aplicar
  correções) e Git são descritos no Handbook, e ambientes de boot ZFS
  (`bectl`) permitem atualizar sem interromper e voltar atrás. No desenho do
  P33VOS, `freebsd-update` é **só caminho de transição registrado** — nunca o
  principal (RI-27).
- **Conclusão:** “não dar suporte ao kernel” é sustentável se (a) usarmos
  kernel/base oficiais sem modificação, (b) nossa camada viver em
  configuração e pacotes separados, e (c) o **M2 — Instalador** e o
  **M4 — Atualizador** nascerem com **pkgbase como caminho principal**
  (base + programas juntos pelo mesmo `pkg`, **ponto de volta ZFS antes** de
  atualizar), reaplicando a camada e com ambiente de boot/snapshot para
  rollback. Isso reforça, não enfraquece, a regra da base oficial do fork suave.

### 2.2 KDE Plasma por pacote oficial, sessão Wayland (D-07, D-08, D-22)

- O Handbook tem capítulo próprio de ambientes gráficos e instrui instalar
  **pacotes oficiais**. Plasma é listado como ambiente suportado
  (pacote `x11/kde` nas versões atuais; `x11/kde5` nas antigas), com
  instalação completa (`pkg install kde`) ou mínima
  (`pkg install plasma6-plasma`, nas versões atuais), gerenciador de login
  SDDM (`pkg install sddm`) e aplicativos KDE por categoria. Fonte oficial
  (árvore de documentação do FreeBSD):
  <https://github.com/freebsd/freebsd-doc/blob/main/documentation/content/en/books/handbook/desktop/_index.adoc>
  Cópia arquivada do capítulo: <https://docs-archive.freebsd.org/doc/14.0-RELEASE/usr/local/share/doc/freebsd/en/books/handbook/desktop/index.html>
- **Conferência de premissa (2026-12-29, D-22) — Plasma 6.8 é só Wayland:**
  o relatório trimestral do KDE no FreeBSD registra que o **Plasma 6.7 é a
  última versão com sessão X11** e que o **6.8 é exclusivo Wayland**, com
  programas X11 atendidos pelo **Xwayland**; o **SDDM já ganhou correções
  para iniciar o login sob KWin Wayland**. E a árvore de ports já atualizou
  o Plasma para **6.8.4 em 01/12/2026** — quem instala pelos pacotes oficiais
  hoje já recebe a sessão Wayland. Fontes oficiais:
  <https://www.freebsd.org/status/report-2026-07-2026-09/kde/> ·
  <https://cgit.freebsd.org/ports/commit/?id=a9ddf21755d34dcf9b4f63567baf4e010a68ee48>
- **Conclusão:** KDE Plasma não exige compilar nem remendar nada, mas a
  sessão do **M6 — Perfil KDE** é **Wayland desde o nascimento** (login SDDM
  sob KWin Wayland) — prometer sessão X11 seria prometer o que o pacote
  oficial não entrega mais (RI-27). O **M8 — Compatibilidade isolada** e programas X11
  antigos rodam via **Xwayland**, com **teste próprio na lista honesta**
  (compartilhamento de tela, GPU e captura são os pontos sensíveis
  conhecidos desse caminho). Para “bem limpo, um de cada” (D-07), o caminho
  é instalação mínima do Plasma + selecionar um aplicativo de cada tipo
  (arquivos, fotos, música, vídeo, documentos, PDF), em vez do metapacote
  cheio. Nomes exatos de pacotes mudam entre versões (kde5 → kde, plasma5 →
  plasma6): a etapa de projeto físico fixa a versão da base e confere os
  nomes nela.

### 2.3 Boot silencioso só com configuração (D-05, D-06)

- O carregador oficial (`loader`) tem variável documentada para calar a
  saída do kernel: **`boot_mute`** — “toda a saída do console do kernel é
  suprimida quando o console está mudo”, manipulável também no sistema
  rodando via `conscontrol`. Página de manual oficial:
  <https://man.freebsd.org/cgi/man.cgi?query=loader&sektion=8&apropos=0&manpath=FreeBSD+12.4-RELEASE>
- Na prática documentada pela comunidade oficial (fórum do FreeBSD), o boot
  silencioso combina `boot_mute="YES"` em `/boot/loader.conf` com
  `rc_startmsgs=NO`/`rc_info=NO` em `/etc/rc.conf`, e `autoboot_delay`
  curto/zero para não mostrar contagem. Isso é **configuração**, não
  alteração do bootloader — dentro de D-06.
- **Ressalva honesta:** o FreeBSD não traz, de fábrica, uma animação de
  abertura simples e familiar nem um “Esc alterna detalhes” pronto como no
  4UOS. Silenciar logs é configuração; a **abertura bonita** (logo/animação)
  e o **Esc para detalhes** são trabalho da nossa camada (tela gráfica
  própria assim que possível + comportamento de tecla definido por nós),
  sem tocar no código do `loader`. O que a firmware da máquina mostra antes
  do sistema (logo do fabricante) também está fora do nosso controle.
- **Conclusão:** “nenhum log visível” é viável por configuração oficial;
  “abertura bonita + Esc” é requisito da nossa camada, a projetar na etapa
  conceitual — sem prometer que o `loader` oficial já faz isso sozinho.

### 2.4 Suporte Linux de fábrica — Linuxulator oficial (D-04)

> **Atualização de 2026-12-28 (D-16/D17):** programa .exe/.msi entra por **compatibilidade isolada** configurado de fábrica (dois cliques em `.exe`/`.msi`, contêiner isolado, lista honesta, nenhuma tela/erro do Wine para leigo); VM de sistema proprietário de terceiro só com licença do usuário, nunca distribuir material de fabricante de terceiro. Circuito vigente: `docs/circuitos/08-compatibilidade.md`.
>
> **Atualização de 2026-12-28 (D-15/D16):** o caminho principal passou a ser **VM Linux invisível** com base Debian (`.deb`) compartilhada dormindo e contêiner isolado por aplicação, dois cliques no pacote, sem loja, terminais avançados atrás de confirmação. O Linuxulator pesquisado abaixo fica como caminho leve complementar. Circuito vigente: `docs/circuitos/06-linux.md`. **Leveza/fluxo super leigo (D-17/D18):** base mínima já na instalação, pronta de fábrica, compartilhada, dormindo e liberando memória, compressão e base compartilhada (sem deduplicação padrão, D45), limpeza automática; janela Instalar → frases de gente → Pronto!/Abrir agora, zero jargão (RF-58, RNF-15/RNF-16).

- O FreeBSD oferece **compatibilidade binária opcional com Linux**:
  instalar e rodar binários Linux **sem modificação**, em i386/amd64/arm64.
  Por padrão vem **desligada**; liga-se com `linux_enable="YES"` no
  `/etc/rc.conf` (o serviço carrega módulos e monta os sistemas de arquivos
  esperados em `/compat/linux`). Programas Linux precisam das bibliotecas
  Linux, fornecidas por pacote oficial de base Linux ou `debootstrap`.
  Capítulo oficial (cópia arquivada; conferir a atual no portal):
  <https://docs-archive.freebsd.org/doc/13.2-RELEASE/usr/local/share/doc/freebsd/books/handbook/linuxemu/>
- A página de manual oficial é explícita sobre o limite: é compatibilidade
  **limitada** de ABI — tradução de chamadas de sistema, sistemas de
  arquivos virtuais Linux, tradução de caminhos para `/compat/linux` — e
  **o FreeBSD não emula o ambiente Linux por completo**; parte das chamadas
  específicas do Linux falta. Manual `linux(4)`:
  <https://man.freebsd.org/cgi/man.cgi?query=linux&sektion=4&apropos=0&manpath=FreeBSD+14.3-RELEASE+and+Ports>
- O próprio Handbook chama a camada de **trabalho em andamento** e aponta a
  wiki oficial do Linuxulator para o estado atual.
- **Leitura para o projeto:** ligar de fábrica é fácil (configuração +
  pacote de base Linux). O difícil — e foi o sofrimento do criador com o
  o problema — é cada programa concreto: bibliotecas faltando, recursos de kernel
  Linux que não existem aqui (ex.: certos mecanismos de sandbox/contêiner
  de navegadores), aceleração gráfica, DRM de vídeo, etc. Por isso D-04
  exige **lista honesta de compatibilidade**: cada programa Linux anunciado
  foi testado, com versão e resultado (funciona / funciona com ressalva /
  não funciona). Navegador principal do sistema deve ser um que roda bem
  nativamente; Programa concreto, se entrar, entra como item testado da lista — nunca
  como promessa genérica “roda tudo de Linux”.

### 2.5 Home isolada por programa — jails/contêineres + ZFS (D-09)

- **Jails** são virtualização em nível de sistema operacional do próprio
  FreeBSD, desde a série 4.x: virtualizam sistema de arquivos, usuários e
  rede sobre o mesmo kernel. Tipos documentados: *thick* (cópia completa da
  base), *thin* (base compartilhada via snapshot OpenZFS ou NullFS), VNET
  (rede própria) e até *Linux jails*. Capítulo oficial (cópia arquivada):
  <https://docs-archive.freebsd.org/doc/14.1-RELEASE/usr/local/share/doc/freebsd/en/books/handbook/jails/>
- Há também capítulo oficial de **contêineres OCI** (imagens, Podman sobre
  jails): <https://docs.freebsd.org/en/books/handbook/containers/>
- **ZFS/OpenZFS** é integrado de fábrica: root-on-ZFS, **ambientes de boot**
  (clones do sistema para atualizar e voltar), snapshots, checksums de
  integridade, datasets separados por uso e suporte a jails, com suporte do
  instalador. Resumo oficial no Handbook:
  <https://docs.freebsd.org/en/books/handbook/book/> (capítulo “The OpenZFS
  Storage Platform”; a busca também devolveu a apresentação oficial em
  <https://papers.freebsd.org/2019/COSCUP/philip-ZFS-filesystem.files/The%20ZFS%20filesystem.pdf>).
- **Leitura para o projeto:** a “home isolada por programa” pode ser
  construída com peças oficiais — um dataset/snapshot ZFS por programa
  (criar/destruir barato, sincronizar = copiar o que foi escolhido para a
  home real antes de destruir) e, onde fizer sentido, jail/contêiner para
  isolar processo e rede. O desenho exato (só home isolada × jail completa
  por programa, como programas gráficos acessam tela/som/arquivos pela
  “porta oficial”) é decisão das etapas conceitual/lógica — com o cuidado
  de não transformar cada programa em uma máquina pesada. Temporária por
  padrão = dataset descartável; permanente opcional = dataset mantido.

### 2.6 Pacotes, programas de fábrica e atualizações simples (D-05, D-07, D-29)

- Software de terceiros vem da **Coleção de Ports** (receitas de compilação)
  e de **pacotes binários** pré-compilados, gerenciados pelo `pkg`
  (instalar, remover, atualizar, auditar vulnerabilidades). Há ramos
  *quarterly* (mais previsível) e *latest*. Capítulo oficial (cópia
  arquivada): <https://docs-archive.freebsd.org/doc/13.2-RELEASE/usr/local/share/doc/freebsd/books/handbook/ports/>
- **Conclusão (D-29, sem loja):** não há loja, catálogo, servidor nem
  curadoria nossos para manter. Os poucos programas de fábrica vêm dos
  pacotes oficiais pelo `pkg` — o mesmo gerenciador que, por **pkgbase**,
  instala e atualiza a própria base (D-22); o resto a pessoa baixa da
  **fonte oficial** do programa e instala por **dois cliques** (`.deb` no
  M7, `.exe`/`.msi` no M8), isolado. Nenhum repositório paralelo mantido
  por nós. Isso mantém o suporte onde D-02 manda: no fabricante.

### 2.7 Instalador próximo/próximo/concluir (D-05)

- O instalador oficial, `bsdinstall`, é **em modo texto** (menus), embora
  possa ser roteirizado por alvos separados — a página de manual oficial
  descreve instalação interativa padrão e subalvos para script:
  <https://cgit.freebsd.org/src/tree/usr.sbin/bsdinstall/bsdinstall.8>
- **Conclusão:** instalador **só gráfico** não vem de fábrica; é peça da
  nossa camada, rodando sobre as ferramentas oficiais de particionamento/
  instalação (ou roteirizando o `bsdinstall`), sem alterar o instalador do
  fabricante no código. É um dos maiores trabalhos do projeto e precisa de
  protótipo testável cedo (máquina virtual), inclusive o caminho de erro
  (“disco errado”, “sem rede”, “cancelar sem quebrar nada”).

### 2.8 Hardware: o limite mais importante (D-05)

- Gráficos modernos (Intel/AMD) usam o pacote oficial `drm-kmod` (módulos
  DRM/KMS fora da base, casados com a versão do kernel) e NVIDIA tem driver
  próprio empacotado; Wi-Fi depende do chip (Intel modernos via
  `iwlwifi`, mais antigos via `iwm`, alguns Realtek/Atheros; outros chips —
  ex. vários MediaTek/Broadcom — sem suporte ou sem firmware). A detecção e
  o carregamento são configuráveis (`kld_list`, grupos `video`/`wheel`),
  mas **não existe driver onde o fabricante/comunidade não fez um**.
- Risco prático conhecido: módulo gráfico de pacote precisa casar com a
  ABI do kernel; atualizar a base sem atualizar o módulo pode quebrar a
  tela — por isso a atualização simples (D-05) tem que atualizar base +
  pacotes **juntos**, com ambiente de boot para voltar.
- **Conclusão:** “hardware se resolve sozinho” vale como **meta dentro do
  hardware suportado**: detectar, instalar o pacote certo e configurar sem
  terminal. Fora da lista de hardware suportado, a resposta honesta é
  avisar no instalador, não deixar a pessoa descobrir sozinha. A lista
  de hardware suportado/testado entra na documentação e no README (D-14).

## 3. Viabilidade — resumo

| Peça do objetivo | Existe oficialmente? | Nosso trabalho |
|---|---|---|
| Kernel/base sem suporte nosso | Sim — base oficial + licença BSD; **pkgbase é o método recomendado na 15.2** | Sistema próprio por camada/módulos separados; M2/M4 com pkgbase principal, ponto de volta ZFS; remendo só mínimo isolado inevitável (D-23) |
| KDE Plasma | Sim — pacote oficial + SDDM; **Plasma 6.8.4 só Wayland** | Seleção mínima, um de cada, visual; sessão Wayland; X11 antigo via Xwayland; Wine em Wayland direto por padrão, Xwayland automático se exigir, testados |
| Boot sem logs | Sim — `boot_mute` + `rc.conf` | Abertura bonita + Esc (camada nossa) |
| Programas Linux | Parcial — Linuxulator oficial | Ligar de fábrica + lista honesta testada |
| Home isolada | Peças sim — ZFS datasets/snapshots, jails | Desenho temporário/permanente, sincronizar, porta oficial |
| Programas/atualização | Sim — `pkg` para programas **e** base (pkgbase) | Interface gráfica simples, ponto de volta ZFS, rollback |
| Instalador | Não — oficial é texto/roteirizável | Construir sobre ferramentas oficiais |
| Hardware automático | Parcial — drivers por chip | Detecção/configuração + lista suportada |

```mermaid
flowchart TB
    Q["Recurso desejado"] --> A{"Dá só com<br/>configuração/camada?"}
    A -->|sim| OK["✅ Entra na camada<br/>com teste"]
    A -->|com limite| LIM["⚠️ Entra declarando<br/>o limite antes"]
    A -->|não| MOD{"Dá por módulo separado<br/>na porta oficial?"}
    MOD -->|sim| OK
    MOD -->|não| FAB["Contribuir ao fabricante,<br/>declarar limite ou<br/>remendo mínimo isolado<br/>inevitável e inventariado"]
```

## 4. Riscos e mitigações

| Risco | Impacto | Mitigação prevista |
|---|---|---|
| Wi-Fi/GPU sem driver no PC da pessoa | Sistema “não funciona” para ela | Lista de hardware suportado; instalador detecta e avisa antes; modo gráfico de reserva quando houver |
| Programa Linux importante não roda (programa concreto) | Frustração; promessa quebrada | Lista honesta testada (D-04); navegador nativo como principal; nunca anunciar sem testar |
| ISO grande demais (> 2 GiB da release) | Não dá para publicar a ISO como asset único | Estratégias na etapa física: imagem mínima + baixar pacotes na instalação, enxugar a seleção, ou canal aprovado pelo criador (D-10) — ISO sempre sem compactar, como asset da release |
| Atualização quebra tela/módulo gráfico | Pessoa fica sem sistema | Atualizar base+pacotes juntos pelo pkgbase; ambiente de boot ZFS/snapshot antes; voltar atrás em poucos cliques |
| Programa .exe/.msi estranha Wayland direto ou exige Xwayland (tela/GPU/captura) | Compartilhar tela, jogo ou captura falha sem aviso | Detecção automática na primeira abertura, escolha guardada no contêiner, reteste após atualizar o Wine e teste próprio na lista honesta do M8 antes de anunciar; limite dito antes (D-22/D-31) |
| Base fixada sai de suporte (15.2 até 30/09/2027) | Sistema sem correção do fabricante | Acompanhar a série 15 (até 31/12/2029), trocar a base registrada em `versoes.md` com volta atrás |
| Nossa camada/módulos/remendos “grudam” na base e impedem trocar a base | Viramos mantenedores de fork sem querer | Camada e módulos separados/reaplicáveis; remendo mínimo inventariado com plano de saída; teste automático “base nova + peças” a cada versão e publicação só verde (D-03/D-23) |
| Home isolada vaza ou perde dados | Segurança/confiança | Isolamento dois sentidos; sincronizar tudo/parte antes de destruir; recuperação só pela porta oficial; testes de vazamento/perda |
| Nome colide com marca/produto | Ter que renomear tudo | Checagem de colisão do codinome histórico e do P33VOS registrada; busca formal de marca antes de fechar o nome oficial elegante |
| Escopo cresce (programas demais) | Sistema pesado, manutenção infinita | Um de cada (D-07); recurso novo sobe os degraus de D-03 |
| Disco do ambiente de trabalho | Travar o projeto | Medido: 147 GB livres; projeto 30–50 GB; GitHub só trabalho próprio < 1 GB (D-10) |

## 5. Alternativas consideradas e descartadas

1. **Fork divergente do FreeBSD / kernel próprio mantido em paralelo** —
   descartado por D-02/D-03/D-23: assumiria suporte eterno de kernel.
   Sistema próprio é camada + módulos separados sobre a base oficial;
   remendo só mínimo isolado quando inevitável. Kernel do zero é o 4UOS.
2. **Base Linux em vez de FreeBSD** — descartado pela decisão de popularizar
   o FreeBSD e pela licença permissiva; além disso, o Linuxulator e as
   jails/ZFS integrados são justamente as peças que queremos aprender.
3. **Só “receita” de pós-instalação** (script que configura um FreeBSD já
   instalado) — insuficiente: não entrega instalador gráfico, boot limpo
   desde o primeiro uso nem experiência de leigo; pode existir como
   ferramenta interna de construção, não como produto final.
4. **Usar uma distribuição FreeBSD pronta de desktop como base** —
   descartado como base principal: herdaria decisões e suporte de terceiros
   e esconderia o aprendizado; continua válido como **referência de estudo**
   de como outros resolveram instalador/hardware.
5. **Prometer compatibilidade Linux total / hardware universal** —
   descartado por honestidade (D-04): a documentação oficial diz que a
   compatibilidade é limitada.

## 6. Fontes oficiais consultadas

Busca feita em 24/12/2026. Links exatamente como devolvidos pela busca;
cópias arquivadas são de versões antigas do Handbook — **antes de
implementar, reconferir cada capítulo na versão atual** no portal oficial.

- Handbook (portal oficial): <https://docs.freebsd.org/en/books/handbook/book/>
- Compatibilidade Linux (Handbook, arquivo 13.2): <https://docs-archive.freebsd.org/doc/13.2-RELEASE/usr/local/share/doc/freebsd/books/handbook/linuxemu/>
- Manual `linux(4)`: <https://man.freebsd.org/cgi/man.cgi?query=linux&sektion=4&apropos=0&manpath=FreeBSD+14.3-RELEASE+and+Ports>
- Jails e contêineres (Handbook, arquivo 14.1): <https://docs-archive.freebsd.org/doc/14.1-RELEASE/usr/local/share/doc/freebsd/en/books/handbook/jails/>
- Contêineres OCI (Handbook atual): <https://docs.freebsd.org/en/books/handbook/containers/>
- Ambientes gráficos/KDE (árvore oficial de documentação): <https://github.com/freebsd/freebsd-doc/blob/main/documentation/content/en/books/handbook/desktop/_index.adoc>
- Ambientes gráficos (Handbook, arquivo 14.0): <https://docs-archive.freebsd.org/doc/14.0-RELEASE/usr/local/share/doc/freebsd/en/books/handbook/desktop/index.html>
- Manual `loader(8)` (`boot_mute`): <https://man.freebsd.org/cgi/man.cgi?query=loader&sektion=8&apropos=0&manpath=FreeBSD+12.4-RELEASE>
- Pacotes e Ports/`pkg` (Handbook, arquivo 13.2): <https://docs-archive.freebsd.org/doc/13.2-RELEASE/usr/local/share/doc/freebsd/books/handbook/ports/>
- Manual `bsdinstall(8)` (árvore oficial de fontes): <https://cgit.freebsd.org/src/tree/usr.sbin/bsdinstall/bsdinstall.8>
- Política de licenciamento: <https://docs.freebsd.org/en/articles/license-guide/>
- ZFS (apresentação em papers.freebsd.org): <https://papers.freebsd.org/2019/COSCUP/philip-ZFS-filesystem.files/The%20ZFS%20filesystem.pdf>
- **Conferência de premissas de 2026-12-29 (D-22):** anúncio oficial do FreeBSD 15.2-RELEASE (pkgbase recomendado; suporte 15.2 até 30/09/2027, série 15 até 31/12/2029): <https://lists.freebsd.org/archives/freebsd-announce/2026-December/000375.html> · KDE on FreeBSD 2026Q3 (Plasma 6.7 último X11, 6.8 só Wayland, SDDM sob KWin Wayland): <https://www.freebsd.org/status/report-2026-07-2026-09/kde/> · ports, Plasma 6.8.4 em 01/12/2026: <https://cgit.freebsd.org/ports/commit/?id=a9ddf21755d34dcf9b4f63567baf4e010a68ee48>

## 7. Conclusão da etapa 2

O caminho “base oficial + pacotes oficiais + nossa camada/módulos separados”
é viável e coerente com D-01…D-14, com a conferência de premissas D-22
(pkgbase principal, sessão Wayland) e com o modelo D-23 de sistema próprio
em fork suave: remendo só mínimo isolado inevitável, teste automático a cada
base nova e contribuição ao fabricante quando genérico. Os três limites que mandam no desenho são:
**hardware suportado**, **compatibilidade Linux parcial** e **tamanho da
ISO**. A etapa 3 transforma isso em requisitos testáveis — incluindo os
requisitos inversos (o que o sistema **não** deve fazer/promete­r).

### Bootloader amigável — evidência e limite (D-24)

A abertura amigável não exige fork divergente: configuração/tema do loader oficial são
o primeiro degrau; se a cara desejada (logo animada, menu simples no Esc,
recuperação visível e passagem limpa ao login) não couber, usa-se peça
separada nossa testada a cada base, e remendo só mínimo isolado inevitável
(D-23). Firmware e Secure Boot são limites da máquina/fabricante, declarados
antes da promessa. Prova exigida: boot gravado, Esc/menu por teclado, voltar
à versão anterior e login limpo em VM e hardware da lista honesta.

Base Linux (D-25): Debian somente de origem oficial verificada, com monitoramento de versão/correção crítica/fim de suporte e reconstrução segura quando atualizar no lugar não bastar; nunca VM velha vulnerável esquecida.

Defesa em camadas contra vírus (D30): a pesquisa sustenta contenção por isolamento, menor poder, base lacrada, remoção inteira do contêiner, ponto de volta e atualização oficial rápida — sem promessa de impossível absoluto nem antivírus (RF-74/RI-32).

## ZFS resiliente — evidência, limite e desempenho (D39)

**ZFS resiliente como grande diferencial (D39/RF-78):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.

A evidência oficial já registrada na seção 2.5 sustenta root-on-ZFS, ambientes de boot, datasets, snapshots e integridade com suporte do fabricante. A conclusão de desenho é usar essas peças oficiais como diferencial visível, sem criar sistema de arquivos nosso nem prometer recuperação de falha física. A prova exigida é desligamento brusco repetido em VM, corrupção induzida detectada, volta ao ponto limpo e medição de desempenho publicada por entrega.
```mermaid
flowchart LR
    G["Gravar"] --> N["Novo estado<br/>sem sobrescrever o bom"]
    N --> C{"Completou<br/>e conferiu?"}
    C -->|"sim"| A["Estado íntegro atual"]
    C -->|"energia caiu"| U["Último estado<br/>íntegro confirmado"]
    A --> P["Ponto de volta<br/>antes de risco"]
    P --> V["Voltar sem<br/>perder o cofre"]
```

## Ambiente gráfico único e original — evidência e limite (D40/RF-79)

**Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).
Evidência do desenho: tema, ícones, fontes, cores, login e menu são camada nossa sobre pacotes oficiais — não exigem fork do ambiente gráfico nem suporte eterno; o que o pacote oficial não permitir tematizar entra pelos degraus D24, nunca por cópia de arte de terceiro. Limite honesto: originalidade reduz risco de marca, sem garantia jurídica absoluta; nome oficial elegante continua em aberto com checagem formal de marca (D41).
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

## Atualização automática e Debian na instalação — desenho e limite (D42/RF-80)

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
