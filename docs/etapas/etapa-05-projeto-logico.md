# Etapa 5 — Projeto lógico

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** como as peças se organizam por dentro, antes de escolher qualquer tecnologia.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Governança e qualidade (D22/RF-66):** riscos, testes/portões, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção, versionamento/releases/rollback e rastreabilidade completa em [`docs/governanca-e-qualidade/`](../governanca-e-qualidade/README.md) — padrão de grande empresa, nada inventado, limite honesto declarado.

> **Estado:** documento completo para leitura do criador (2026-12-28),
> coerente com o conceitual aprovado e a matriz de viabilidade (§14 da
> etapa 4). Nenhuma implementação nova antes de estar tudo redondo.
>
> Metodologia P33V3S, etapa 5 de 12. Entrada: o conceito da
> [etapa 4](etapa-04-projeto-conceitual.md) (domínio, atores, glossário,
> UC-01…UC-11, imagem conceitual). Saída: os módulos da nossa camada, as
> interfaces entre eles, os fluxos principais e as decisões de arquitetura
> (ADRs) — ainda sem amarrar tecnologia/versão, que é a etapa 6.

Princípio que governa tudo aqui: **fork suave (sistema derivado) divergente
(D-23).** Mudança complexa mora primeiro na camada, depois em módulo
separado nas portas oficiais do kernel, depois em contribuição ao
fabricante; remendo só mínimo isolado quando inevitável, inventariado e
testado a cada base nova. Desenho que exige remendo espalhado está errado e
volta para a prancheta (ADR-001/ADR-012).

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


## 1. Módulos

```mermaid
flowchart TB
    subgraph camada["Nossa camada"]
        config["M1 · Configuração<br/>ajustes declarativos sobre a base oficial"]
        instalador["M2 · Instalador<br/>base por pkgbase"]
        prog["M3 · Programas"]
        atualizador["M4 · Atualizador<br/>pkgbase + ponto de volta ZFS"]
        guardiao["M5 · Guardião"]
        perfil["M6 · Perfil KDE<br/>desktop limpo · sessão Wayland"]
        linux["M7 · Linux invisível<br/>Debian + contêineres"]
        M8["M8 · Compatibilidade isolada<br/>contêiner por aplicação · Wayland direto"]
    end
    base["Base oficial FreeBSD<br/>kernel · bootloader · sistema-base · pacotes oficiais"]
    modsep["Módulos separados nossos<br/>portas oficiais do kernel"]
    camada --> modsep --> base
    config -->|"aplica ajustes por<br/>arquivos oficiais"| base
    instalador -->|"instala a base oficial<br/>+ a nossa camada"| base
    prog -->|"seleção de fábrica<br/>dos pacotes oficiais"| base
    atualizador -->|"atualiza base e programas<br/>pelo pkgbase (mesmo pkg)"| base
    guardiao -->|"cria pastas isoladas e<br/>controla a fronteira"| base
    perfil -->|"perfil do KDE Plasma Wayland<br/>SDDM sob KWin Wayland"| base
    linux -->|"VM invisível Debian<br/>contêiner por aplicação"| base
    M8 -->|"compatibilidade isolada configurado<br/>contêiner por aplicação"| base
```

### M1 — Configuração

O coração da nossa camada: o conjunto **declarativo e versionado** de ajustes
que transforma um FreeBSD oficial recém-instalado neste sistema. Cada ajuste é
um arquivo de configuração oficial (ou valor oficial) com comentário didático
em português dizendo o que faz, por que existe e o que quebra se sair.
Responsabilidades: boot silencioso com Esc para detalhes (UC-01/UC-08) usando
o mecanismo oficial de tela de boot; serviços de desktop ligados; rede,
som, vídeo e energia com padrões sensatos para casa; idioma/teclado/fuso
padrão; política de contas e permissões do usuário comum (D-18: uma conta só,
comum no dia a dia, elevação com senha só para a ação aprovada, `root`
trancado sem login direto; família opcional com cofres separados; empresa
só futuro registrado). Interface: é **dado**, não programa — quem aplica é o
instalador (M2) na instalação e o atualizador (M4) quando a camada muda.
Regra: ajuste que não couber em mecanismo oficial sobe os degraus de D-23
(módulo separado → contribuir ao fabricante → remendo mínimo isolado
inevitável); nunca remendo espalhado ou silencioso.

### M2 — Instalador

Telas guiadas do UC-02: idioma/teclado → disco (com aviso claro e
confirmação do que será apagado) → **uma conta só** (nome e senha, comum no
dia a dia e autorizada a aprovar administrador — D-18) → progresso → reiniciar no
sistema instalado. **Não é do zero inteiro: são duas camadas.** A cara é
nossa, do zero — janela gráfica em tela cheia, logo, textos simples,
passo a passo simples e guiado, barra de progresso e erro em linguagem de
gente (detalhe técnico no registro, visível com Esc). O motor é oficial:
particionar, formatar, copiar o sistema, criar o usuário e configurar o
boot são operações delicadas que as ferramentas oficiais da base já sabem
fazer; o instalador chama essas ferramentas na ordem certa e traduz o
resultado para a tela. Reinventar particionamento do zero seria o caminho
para apagar o disco errado de alguém. Por baixo, duas fases, nesta ordem:
(1) instala a **base oficial por pkgbase** — o sistema base empacotado,
**método de instalação recomendado** do fabricante na 15.2 (D-22/RF-67),
com ZFS e ambientes de boot por padrão para o ponto de volta; (2) aplica a nossa
camada (M1 + M6 + M7 + programas selecionados), deixa `root` trancado sem
login direto e já deixa a home oficial
como cofre e o Guardião (M5) configurado, sem a pessoa precisar saber que
isso existe. Ele nunca compila nem altera kernel/bootloader. Avisos da
matriz de viabilidade (hardware, Secure Boot) aparecem **antes** do ponto
de não retorno. Cancelar antes da escrita no disco não altera nada.
Interface com o sistema: registro (log) legível do que fez, para
diagnóstico, sem expor senha.

### M3 — Programas (sem loja, D-29)

**Não há loja de instalação**: sem catálogo, servidor nem curadoria nossos
para manter. O M3 é só a **seleção enxuta e versionada** dos poucos
programas de fábrica, um de cada, vindos dos **pacotes oficiais** da base
(`pkg`/pkgbase) e atualizados junto dela pelo M4. O resto a pessoa baixa da
**fonte oficial** do programa e instala por **dois cliques** — `.deb` pelo
M7, `.exe`/`.msi` pelo M8 — sempre isolado pelo Guardião (M5), com lista
honesta barrando antes o que não funciona. Nenhuma tela de descoberta nossa,
nenhum nome técnico de pacote como informação principal.

### M4 — Atualizador

Atualiza base oficial, programas oficiais instalados, nossa camada e VM Debian automaticamente, sem senha nem clique (UC-05) pelo **pkgbase**
— base e programas juntos pelo mesmo gerenciador `pkg`, o método recomendado
do fabricante na 15.2 (D-22/RF-67); `freebsd-update` só como caminho de
transição registrado, nunca o principal. Garante **volta atrás** (UC-09):
**antes** de atualizar, cria o **ponto de volta ZFS** (ambiente de boot);
se algo quebrar, volta sem reinstalar e sem perder a home real. Avisa em
linguagem clara quando precisa reiniciar e, ao reiniciar, o circuito volta
pelo boot silencioso. Nunca atualiza "por fora" dos canais oficiais, nunca
sem ponto de volta, nem substitui binário da base por versão nossa.

### M5 — Guardião

O módulo mais nosso de todos. Responsabilidades: criar e aposentar a pasta
isolada de cada programa — no nascimento, povoando-a com a **cópia da
estrutura da home real filtrada pela lista de sensíveis** (pastas,
configurações comuns, fontes, tema, idioma; documentos, fotos, senhas,
chaves, histórico e arquivos pessoais nunca copiam por padrão; lista segura
de fábrica, ajustável pelo usuário com registro, valendo para os nascimentos
seguintes — ajuste de 27/12/2026); lançar cada programa enxergando **só** a
pasta dele como home; apresentar a janela de sincronização dos dois sentidos
(UC-07, tela 4 do conceito); registrar o que atravessou a fronteira, quando e
por escolha de quem; e recusar qualquer passagem não escolhida pelo usuário.
A cópia é de verdade, não atalho/espelho: escrita do programa fica nela até
a sincronização aprovada, e home permanente só recebe a cópia no nascimento.
Interfaces: a instalação por dois cliques (M7/M8) pede "crie a pasta deste programa"; o desktop/perfil
(M6) pede "abra este programa isolado" e "abra este arquivo da home real
naquele programa" (que vira sincronização explícita, nunca acesso direto); o
usuário conversa com ele só pela janela de sincronização. O desenho de
conceito e as regras da fronteira estão em
[`docs/conceito/home-isolada.md`](../conceito/home-isolada.md); a tecnologia de
isolamento é fixada na etapa 6, sempre sobre mecanismos oficiais da base.

### M6 — Perfil KDE

O desktop limpo como **perfil versionado** do KDE Plasma, em **sessão
Wayland desde o nascimento** (D-22/RF-68): o Plasma 6.8.4 dos pacotes
oficiais é exclusivo Wayland (6.7 foi o último com sessão X11), então o
login é **SDDM sob KWin Wayland** e nunca se promete sessão X11. Barra
embaixo com menu de programas e relógio, poucos ícones, papel de parede e tema
roxo/preto em arte própria, dois cliques para abrir, login simples (tela 2
do conceito) e atalhos sensatos. Programa X11 antigo aparece via
**Xwayland**, provado na lista honesta. Também é a cara da **elevação** (D-18): janela do sistema
com frase simples pedindo a senha só para a ação de administrador, fora do
alcance de qualquer programa isolado. É configuração do KDE entregue para cada usuário novo, não
um fork do KDE: atualizar o KDE pela base não pode quebrar o perfil, e o
perfil não pode impedir o usuário de personalizar depois — ele é o ponto de
partida limpo, não uma gaiola. Captura real do perfil é comparada com a
imagem conceitual a cada entrega.

### M7 — Linux invisível (D-15/D16)

Mantém a **VM Linux invisível** com uma base compartilhada — **só Debian
(`.deb`)**, D28; outros formatos de pacote fora do desenho inicial, sem promessa —
dormindo até ser chamada, e um **contêiner isolado por aplicação** dentro dela. Dois cliques num
pacote: reconhece o pacote, acorda a base, cria o contêiner, instala
dependências e ambiente de execução dentro dele, cria ícone e abre. **Sem loja** (D-29): o arquivo vem da fonte oficial. Desinstalar remove o contêiner, perguntando guardar arquivos.
Terminais específicos (FreeBSD/Debian/contêiner) atrás de confirmação,
sem alcançar a home oficial, com ponto de volta. Linuxulator oficial pode
ser caminho leve complementar, nunca a única promessa. **Leveza e fluxo
super leigo (D-17):** base mínima já na instalação, pronta de fábrica, compartilhada, dormindo e liberando memória,
compressão e base compartilhada (sem deduplicação padrão, D45), limpeza automática e desinstalar devolvendo o
espaço; janela nome/desenho/botão **Instalar**, barra com frases de gente,
**Pronto!**/**Abrir agora**, ícone e zero jargão (RF-58, RNF-15/RNF-16).
Mantém a **lista
honesta** versionada (funciona / ressalva / não funciona / não testado).
Circuito completo: `docs/circuitos/06-linux.md`.

### M8 — Compatibilidade isolada (D-16/D17)

Mantém o **Wine escondido na camada, configurado de fábrica**: dois cliques
num `.exe`/`.msi` instala **isolado no contêiner da aplicação**, cria ícone e
abre como programa comum, sem nenhuma tela, nome ou erro do Wine para a
pessoa comum. Mantém a **lista honesta** programas .exe/.msi e barra antes, com mensagem
simples, o que não funciona. **VM de sistema proprietário de terceiro só com licença do
próprio usuário — nunca distribuir sistema proprietário de terceiro nem material do fabricante dele.** Terminal avançado do
contêiner atrás de confirmação, sem alcançar a home oficial, com ponto de
volta. A janela do programa roda em **Wayland direto por padrão** na sessão
Wayland do M6 — Perfil KDE; **Xwayland só quando o programa exigir**, com
detecção automática na primeira abertura, escolha guardada no contêiner e
reteste após atualização do Wine, sem a pessoa ver a escolha (D-31/RF-76).
**Teste próprio na lista honesta** — compartilhamento de tela, GPU e captura
são os pontos sensíveis dos dois caminhos. Circuito
completo: `docs/circuitos/08-compatibilidade.md`.

## 2. Interfaces entre módulos (contratos)

| De → Para | Contrato (o que um pode pedir ao outro) |
|-----------|----------------------------------------|
| M2 Instalador → M1/M6/M7 | "Aplique a camada/perfil/compatibilidade nesta instalação nova" — idempotente: aplicar duas vezes dá o mesmo resultado. |
| M3 Programas → M5 Guardião | "Crie a home isolada do programa X" / "aposente a pasta de X (com ou sem apagar)". |
| M3 Programas → M7 Lista honesta | "Qual o estado deste programa Linux?" → funciona / ressalva / não funciona / não testado. |
| Desktop/arquivos → M7 | "Dois cliques neste .deb": instala no contêiner e cria ícone, ou explica antes por que não dá. |
| Desktop/arquivos → M8 | "Dois cliques neste .exe/.msi": compatibilidade isolada instala no contêiner e cria ícone, ou explica antes em linguagem simples. |
| M8 → M5 Guardião | Sincronização de arquivos do contêiner .exe/.msi só pela porta oficial aprovada. |
| M7 → M5 Guardião | Sincronização de arquivos do contêiner só pela porta oficial aprovada. |
| M6 Perfil KDE → M5 Guardião | "Abra o programa X isolado" / "entregue este arquivo da home real ao programa X" (vira sincronização escolhida). |
| M4 Atualizador → M1/M6/M7 | "Reaplique a camada na versão nova" — sem tocar na home real nem nas pastas isoladas. |
| M5 Guardião → usuário | Janela de sincronização: listar, marcar, sincronizar, ver histórico do que atravessou. |
| Qualquer módulo → base oficial | Configuração, pacote, canal oficial ou módulo separado nas portas oficiais. Remendo só mínimo isolado/inventariado de D-23; nunca divergência silenciosa. |
| Build/testes → base nova | Montar base oficial nova + camada + módulos + remendos ainda justificados; teste automático de boot/circuitos/regressão; publicar só verde (RF-70). |
| M2/M4 → base oficial | Instalar/atualizar a base por **pkgbase** (caminho principal); `freebsd-update` só transição registrada; M4 cria **ponto de volta ZFS antes** (RF-67). |
| M6/M8 → sessão gráfica | Sessão **Wayland** (SDDM sob KWin Wayland); M8 em **Wayland direto por padrão** (Xwayland automático se exigir); X11 antigo só via **Xwayland** testado na lista honesta; nunca sessão X11 (RF-68). |
| M2/M1/M6 → contas (D-18) | M2 cria a conta única comum; M1 fixa a política (elevação curta, `root` trancado); M6 desenha login e janela de elevação com frase simples. Programa isolado não tem canal de elevação. |

Regras dos contratos: nenhum módulo escreve na home real exceto o Guardião, e
só com escolha explícita do usuário; nenhum módulo guarda senha; todo erro
que chega ao usuário é frase clara com o que fazer, e o detalhe técnico vai
para o registro (log), não para a tela.

## 3. Fluxos principais

### 3.1 Ligar e entrar (UC-01 + UC-08)

```mermaid
sequenceDiagram
    actor U as Usuário
    participant F as Firmware (UEFI)
    participant B as Base oficial (bootloader/kernel originais)
    participant C as M1 Configuração (boot silencioso)
    participant K as M6 Perfil KDE (login SDDM/KWin Wayland, desktop Wayland)
    U->>F: liga o computador
    F->>B: entrega o boot ao bootloader oficial
    B->>C: sobe com a tela de boot configurada
    C-->>U: só o logo animado
    opt apertar Esc
        U->>C: Esc
        C-->>U: mensagens reais de boot (Esc de novo volta ao logo)
    end
    B->>K: sistema pronto, tela de login (SDDM sob KWin Wayland)
    U->>K: senha
    K-->>U: desktop limpo Wayland, pronto para dois cliques
```

### 3.2 Abrir programa e sincronizar arquivo (UC-03 + UC-07)

```mermaid
sequenceDiagram
    actor U as Usuário
    participant K as M6 Perfil KDE
    participant G as M5 Guardião
    participant P as Programa (home isolada)
    participant H as Home real
    U->>K: dois cliques no programa
    K->>G: abra o programa isolado
    G->>P: lança enxergando só a pasta dele
    P-->>U: programa aberto, sem ver a home real
    U->>G: quero editar esta foto da minha home
    G-->>U: janela de sincronização (marcar arquivos)
    U->>G: marca a foto e clica Sincronizar
    G->>H: lê só o arquivo marcado
    G->>P: entrega a cópia na pasta isolada
    Note over P,H: o caminho de volta é o mesmo,<br/>sempre marcado pelo usuário
```

### 3.3 Instalar por dois cliques, sem loja, e atualizar (UC-04 + UC-05 + UC-09)

```mermaid
flowchart LR
    a["Dois cliques no arquivo<br/>da fonte oficial (sem loja)"] --> b{"Programa Linux ou .exe/.msi?"}
    b -->|"de fábrica"| c["Já vem instalado<br/>do pacote oficial"]
    b -->|"sim"| d{"Lista honesta (M7)"}
    d -->|"funciona / ressalva"| c
    d -->|"não funciona"| e["Sistema explica e<br/>não instala"]
    c --> f["Guardião (M5) cria<br/>a home isolada"]
    f --> g["Programa no menu,<br/>dois cliques para abrir"]
    h["Aviso de atualização (M4)"] --> i["Um clique: ponto de volta ZFS<br/>e atualiza pelo pkgbase"]
    i --> j{"Deu certo?"}
    j -->|"sim"| k["Segue a vida;<br/>reinicia se precisar"]
    j -->|"não"| l["Volta atrás (UC-09)<br/>sem perder a home real"]
```

### 3.4 Aprovar administrador só no momento certo (UC-11, D-18)

```mermaid
sequenceDiagram
    actor U as Pessoa (conta comum)
    participant S as Sistema (M6/M1)
    participant A as Ação de administrador
    participant P as Programa isolado
    U->>S: pede ação do sistema
    S-->>U: frase simples + senha
    alt senha certa
        U->>S: senha
        S->>A: libera só esta ação
        A-->>S: terminou, poder acaba
    else cancelar ou senha errada
        S-->>U: nada foi feito, sem quebra
    end
    P--xS: sem poder admin, não pede elevação
```

```mermaid
stateDiagram-v2
    [*] --> ContaComum: criada na instalação
    ContaComum --> ElevacaoPedida: ação de administrador
    ElevacaoPedida --> ContaComum: cancelar ou senha errada
    ElevacaoPedida --> PoderDaAcao: senha certa
    PoderDaAcao --> ContaComum: ação terminou
    note right of ContaComum: root trancado, sem login direto
```

## 4. Dados lógicos (o que o sistema guarda, conceitualmente)

| Dado | Dono | Observação |
|------|------|------------|
| Configuração da camada (M1) e perfil KDE (M6) | Projeto (versionado) | Dado declarativo com comentário didático; aplicar é idempotente. |
| Lista honesta de compatibilidade Linux (M7) | Projeto (versionado) | Estado + ressalva + data/versão da prova, por programa. |
| Lista de programas selecionados | Projeto (versionado) | Curta e justificada item a item (etapa 6). |
| Home real do usuário | Usuário | Intocável pelos programas; só o Guardião atravessa, com escolha explícita. |
| Pasta isolada de cada programa | Programa (via Guardião) | Nasce cópia da estrutura da home real sem o sensível; configuração, cache e arquivos do programa moram aqui. |
| Lista de sensíveis | Guardião (ajustável pelo usuário) | O que nunca copia por padrão no nascimento da pasta isolada; fábrica segura, ajuste registrado e só para nascimentos seguintes. |
| Histórico de sincronizações | Guardião | O que atravessou, quando, em que sentido, por escolha de quem. |
| Estado anterior à atualização | Atualizador (M4) | É o que permite a volta atrás do UC-09. |
| Registros (logs) de instalação/atualização | M2/M4 | Para diagnóstico; nunca contêm senha. |
| Conta única e política de elevação | M1/M2/M6 (mecanismo oficial da base) | Conta comum no dia a dia; elevação só da ação; `root` trancado; nenhum módulo guarda senha. Família opcional com cofres separados; empresa futuro registrado. |

## 5. Decisões de arquitetura (ADRs)

**ADR-001 — Base oficial, camada por cima.** Contexto: queremos sistema
próprio sem virar mantenedores de kernel. Decisão: kernel/bootloader/base
originais; tudo nosso é configuração, programa da camada ou módulo separado
nas portas oficiais, com remendo só pela exceção mínima de ADR-012.
Consequências: suporte do fabricante preservado e correção oficial entra
trocando a base. Alternativa descartada: fork divergente (suporte eterno).

**ADR-002 — KDE Plasma como desktop, perfil nosso versionado.** Contexto:
desktop familiar, barra embaixo, dois cliques. Decisão: KDE Plasma da base +
perfil limpo nosso (M6), em fork suave do KDE, em **sessão Wayland** (ADR-011).
Consequências: visual idêntico ao conceito perseguido por perfil/tema;
usuário pode personalizar depois; atualização do KDE não pode quebrar o
perfil (teste na etapa 6).

**ADR-003 — Boot silencioso com Esc para detalhes.** Contexto: usuário comum
não deve ver texto de boot; diagnóstico precisa das mensagens reais. Decisão:
logo animado por padrão, **Esc** alterna para as mensagens e volta — nunca
Ctrl+Alt+Del, que o firmware intercepta (lição já aprendida no projeto irmão
4UOS). Consequências: configuração oficial de tela de boot na camada M1;
critério de aceite próprio na etapa 7.

**ADR-004 — Home isolada por programa, fronteira só pelo Guardião.**
Contexto: programa curioso/comprometido não pode ler a home inteira, e o
usuário não deve expor tudo para usar um programa. Decisão: pasta isolada por
programa e sincronização explícita nos dois sentidos, vigiada pelo Guardião
(M5); a pasta nasce como **cópia da estrutura da home real sem o sensível**
(lista segura de fábrica, ajustável pelo usuário — ajuste de 27/12/2026),
para programa honesto não estranhar home vazia. Consequências: abrir arquivo
da home vira fluxo visível e escolhido; nenhum atalho de conveniência fura a
fronteira; a cópia nunca é atalho/espelho da home real. Detalhe e modelo de ameaça em
[`docs/conceito/home-isolada.md`](../conceito/home-isolada.md).

**ADR-005 — Linux invisível + lista honesta (atualizado 2026-12-28).**
Contexto: programas Linux são parte da promessa, mas a camada tem limites
reais. Decisão: Linuxulator da base ativado/configurado por nós (M7) e lista
honesta versionada lida na instalação por dois cliques. Consequências: nunca prometer "roda tudo";
programa que não funciona é barrado na instalação com explicação, não quebra depois.

**ADR-008 — Compatibilidade isolada + lista honesta (2026-12-28).**
Contexto: programa .exe/.msi é pedido natural de quem só quer usar, mas a
base oficial não tem compatibilidade .exe/.msi e distribuir sistema proprietário de terceiro é proibido
juridicamente para nós. Decisão: Wine escondido na camada e configurado de
fábrica (M8), contêiner isolado por aplicação, lista honesta barrando antes
com mensagem simples; VM de sistema proprietário de terceiro só com licença do próprio
usuário. Consequências: nenhuma tela/erro do Wine para leigo; nunca prometer
"todo programa .exe/.msi"; nenhum material do fabricante de terceiro no sistema.

**ADR-006 — Sem loja: programas de fábrica e atualizador sobre os canais oficiais, com volta atrás (D-29).**
Contexto: instalar e atualizar precisam ser simples e seguros, sem loja/
catálogo/servidor/curadoria nossos para manter. Decisão: M3 é só a seleção
de fábrica dos pacotes oficiais e M4 atualiza pelos canais oficiais da base
e da camada; o resto entra por dois cliques da fonte oficial (M7/M8),
isolado; M4 cria o **ponto de
volta ZFS antes** de atualizar (UC-09) e atualiza a base por **pkgbase**
(ADR-010). Consequências: nada de repositório paralelo inventado nem binário
substituído; volta atrás é requisito, não favor.

**ADR-007 — Instalador que instala a base oficial e depois a camada.**
Contexto: instalar tem de ser simples para quem só quer usar (UC-02). Decisão: M2 em
telas guiadas, em duas fases (base oficial pelo caminho oficial → nossa
camada). Consequências: a ISO é a base oficial + camada embutida (build na
etapa 6), sem kernel/bootloader alterados em nenhum momento.

**ADR-009 — Contas: usuário comum primeiro (2026-12-28).** Contexto: quem
vem do a pessoa comum usa uma conta só para tudo, mas viver como administrador
expõe o sistema a qualquer programa. Decisão: uma conta criada na
instalação, comum no dia a dia e autorizada a aprovar administrador;
elevação com senha só no momento certo, em janela do sistema com frase
simples, poder acabando ao terminar a ação; `root` trancado sem login
direto; programa isolado sem admin e sem canal de elevação. Família
opcional com contas/cofres separados (só a designada eleva); empresa
(contas, regras, aprovação remota, cadastro central, suporte registrado)
fica como futuro registrado, fora do escopo inicial. Consequências:
simplicidade de conta única sem poder aberto; nenhum módulo guarda senha.

**ADR-010 — pkgbase como caminho principal de instalar/atualizar a base
(2026-12-29, D-22).** Contexto: a especificação tratava a base empacotada
como “ainda em evolução” e o `freebsd-update` como caminho de atualização;
o anúncio oficial do FreeBSD 15.2-RELEASE diz que o sistema base empacotado
é o **método de instalação recomendado**. Decisão: M2 instala e M4 atualiza
com **pkgbase como caminho principal** — base e programas pelo mesmo `pkg`,
**ponto de volta ZFS antes** de atualizar — e `freebsd-update` só como
caminho de transição registrado. Consequências: um só gerenciador para base
e programas (módulo gráfico casa com o kernel na mesma operação); suporte
do fabricante reforçado, base continua do fabricante, em fork suave; datas de suporte da base
(15.2 até 30/09/2027, série 15 até 31/12/2029) acompanhadas em `versoes.md`
(RNF-19). Alternativa descartada: nascer com `freebsd-update` principal e
migrar depois — seria nascer no caminho que o fabricante já aposentou como
recomendação.

**ADR-011 — Sessão Wayland desde o nascimento; X11 antigo via Xwayland; Wine em Wayland direto por padrão, Xwayland automático se exigir
(2026-12-29, D-22).** Contexto: nenhum documento dizia qual é a sessão
gráfica; o relatório KDE on FreeBSD 2026Q3 registra Plasma 6.7 como último
com sessão X11 e **6.8 exclusivo Wayland**, SDDM já corrigido para login sob
KWin Wayland, e os ports já entregam **Plasma 6.8.4** (01/12/2026). Decisão:
M6 nasce em **sessão Wayland** com login **SDDM sob KWin Wayland**; programas X11 antigos rodam via **Xwayland**; M8/Wine roda em **Wayland
direto por padrão**, com Xwayland automático só se o programa exigir
(ADR-016/D-31/RF-76), com **teste próprio na lista honesta**
(compartilhamento de tela, GPU e captura). Consequências:
nunca prometer sessão X11 (RI-27); captura/compartilhamento de tela e GPU
viram item provado, não surpresa. Alternativa descartada: fixar Plasma 6.7
para manter X11 — seria nascer numa versão que o pacote oficial já deixou
para trás.

**ADR-012 — Fork suave (sistema derivado) com suporte do FreeBSD oficial (2026-12-29,
D-23).** Contexto: o criador quer mudanças complexas e identidade própria
sem perder correções oficiais nem assumir suporte eterno. Decisão: ordem
obrigatória camada **M1 — Configuração** a **M8 — Compatibilidade isolada** → módulo
separado nas portas oficiais → pacote oficial/contribuição ao fabricante →
remendo mínimo isolado só quando inevitável, com inventário, dono, motivo,
teste, revisão e plano de saída. A cada base/correção oficial, montar a
combinação nova, reaplicar as peças, rodar teste automático e publicar só
verde; peça incompatível é corrigida/desligada/removida, nunca segura a
correção. Consequências: complexidade própria em fork suave; módulo/remendo
continuam exigindo prova a cada base. Detalhe:
[`docs/arquitetura/modelo-sistema-proprio.md`](../arquitetura/modelo-sistema-proprio.md).

> **Plano em partes (2026-12-28):** instalador nosso sobre ferramentas
> oficiais → bootloader amigável sobre o oficial → kernel configurado/módulos separados,
> base completa e oficial, sem suporte nosso à base — detalhe na
> [etapa 7, seção 2.1](etapa-07-planejamento.md).

## 6. O que esta etapa entrega para a próxima

- Módulos M1–M8 com responsabilidades e fronteiras claras (seção 1).
- Contratos entre módulos e regras invioláveis dos contratos (seção 2).
- Fluxos de ligar/entrar, abrir/sincronizar e instalar/atualizar (seção 3),
  rastreáveis aos UC da etapa 4.
- Dados lógicos e seus donos (seção 4).
- ADRs 001–012 (seção 5): a etapa 6 fixa tecnologia/versão **dentro** destas
  decisões; mudar um ADR é decisão nova, registrada e aprovada pelo criador.

---

## 7. Circuitos lógicos completos (diagramas por módulo e fluxo)

A visão de circuitos ganhou **parte dedicada** a pedido do criador em
2026-12-28: [`docs/circuitos/`](../circuitos/README.md), um documento por
circuito — geral, boot/login, instalador, estados da home isolada,
sincronização, atualização com volta atrás, Linux, contratos/fronteiras, programas .exe/.msi e contas/segurança —
cada um com diagrama Mermaid, passo a passo, falhas e rastreabilidade.
O caminho antigo `docs/arquitetura/circuitos-logicos.md` fica como
apontamento. Regras que os
circuitos garantem:

1. **Único caminho para a home oficial:** M5 Guardião, com aprovação do
   usuário item a item e histórico de cada travessia.
2. **Caminho para a base no fork suave:** configuração, pacote, canal oficial ou
   módulo separado nas portas oficiais — base por **pkgbase** (D-22), sessão
   **Wayland**; remendo só mínimo isolado/inventariado de D-23.
3. **Falha segura:** atualização que não sobe volta atrás; programa Linux
   que não funciona é barrado antes, com explicação; caixa destruída sem
   aprovação não leva nada para o cofre.
4. **Idempotência:** aplicar a camada duas vezes dá o mesmo resultado
   (M2 e M4 dependem disso).
5. **Sem senha guardada:** nenhum módulo armazena senha do usuário; login é
   da base/perfil, sincronização não pede senha de novo.

## 8. Rastreabilidade circuito → requisito → teste

| Circuito | Requisitos / casos | Prova |
|---|---|---|
| Boot/login | UC-01, UC-08; boot silencioso e Esc | e2e no QEMU/painel; captura vs. conceito |
| Instalador | UC-02; RF-01…RF-06, RF-67; avisos RI-19…RI-22 | instalar em disco virtual por pkgbase; cancelar não altera disco |
| Desktop/dois cliques | UC-03; perfil KDE M6; RF-68 | e2e abrir programa/arquivo em sessão Wayland; login SDDM/KWin Wayland; captura real |
| Programas sem loja | UC-04, UC-06; RF-18, RF-75 | fábrica dos pacotes oficiais; dois cliques da fonte oficial, isolado, sem catálogo nosso |
| Atualização | UC-05, UC-09; RF-67, RF-70 | atualizar pelo pkgbase com ponto de volta ZFS; base nova + peças com teste automático verde; falha bloqueia/volta atrás sem perder home |
| Fork suave (sistema derivado) | RN-12, RF-69, RF-70, RNF-20, RI-28; ADR-012 | inventário sem divergência silenciosa; degrau de cada mudança registrado; remendo com ciclo de vida |
| Home isolada | UC-07; RF-47, HI-RF-13 | leitura negada + HI-CA-14 (zero sensível) |
| Sincronização | UC-07 | e2e marcar/aprovar/histórico nos dois sentidos |
| Linux | UC-06; D10/D11/D16/D18; RF-58, RNF-15/RNF-16 | fluxo leigo Instalar→Pronto! sem jargão; medições de leveza; programa da lista abre; barrado explica simples |
| programas .exe/.msi | UC-10; D17/D34; RF-53…RF-57, RF-68, RF-76 | .exe/.msi da lista abre sem ver Wine, em Wayland direto por padrão e Xwayland automático se exigir (tela/GPU/captura na lista honesta); fora da lista barra antes; sem material do fabricante de terceiro |
| Contas e segurança | UC-11; D19; RF-59…RF-63, RNF-17, RI-25 | conta única comum; elevação só da ação; root recusado; programa sem admin; família/cofres; sem empresa no escopo inicial |
| Base oficial | RN-01, RN-02; ADR-001/ADR-012 | hash oficial como regra; divergência só inventariada e testada |

Requisitos completos e critérios de aceite na
[etapa 3](etapa-03-requisitos.md); fronteiras do possível na matriz da
[etapa 4, §14](etapa-04-projeto-conceitual.md).
> D24: ADR-012 registra o modelo de fork suave (sistema derivado).

**ADR-013 — Bootloader amigável sobre o oficial (2026-12-29, D-24):**
cara nossa por configuração/tema oficiais primeiro; peça separada testada a
cada base se não bastar; remendo só pela exceção ADR-012. Esc sempre alcança
detalhes, menu simples e voltar à versão anterior; firmware é limite
declarado. Consequência: **M1 — Configuração** guarda a abertura,
**M6 — Perfil KDE** recebe passagem limpa ao login e **M4 — Atualizador**
não publica base nova sem repetir o teste de boot/menu/recuperação.

**ADR-014 — Ciclo de vida da base Linux (2026-12-29, D-25):** **M7 — Linux invisível** inventaria versão/suporte/correções de Debian, usa só origem oficial verificada, atualiza no lugar quando seguro e refaz VM/base com ponto de volta/migração/teste quando houver nova versão, correção crítica ou fim de suporte. Base velha vulnerável nunca fica esquecida.

**ADR-015 — Defesa em camadas contra vírus (D30):** contenção por contêiner/caixa do M5 — Guardião (e M7/M8 nos seus mundos), base lacrada, menor poder do M1/M6, remoção inteira, ponto de volta e atualização rápida do M4 — Atualizador. Alternativa rejeitada: prometer antivírus/impossível absoluto (RI-32). Requisitos RF-74/RNF-21/CU-17, risco R-16.

**ADR-016 — Wine em Wayland direto por padrão; Xwayland automático (2026-12-29, D-31):** M8 nasce todo programa .exe/.msi em Wayland direto; detecção automática na primeira abertura, troca para Xwayland só se o programa exigir, escolha guardada no contêiner, reteste após atualização do Wine e pessoa comum sem ver/escolher o caminho. Alternativa rejeitada: Xwayland como padrão para tudo. Requisitos RF-76/RI-34/CU-18, risco R-17, circuito 08.

**ADR-017 — Porta do especialista: base é casca lacrada (2026-12-29, D38):** M1 guarda a política da casca e M6 desenha a mensagem clara; usuário comum não instala na base (tudo isolado por cima via M3/M5/M7/M8); pessoa experiente só por caminho técnico deliberado com ação humana consciente, cancelar visível, confirmação expressa, registro e ponto de volta do M4. Alternativa rejeitada: instalação comum na base ou porta automática/escondida que programa possa disparar. Requisitos RF-77/RI-35/CU-19, risco R-18, circuito 09.

**ADR-018 — ZFS resiliente como grande diferencial (2026-12-29, D39):** M1 — Configuração mantém a política ZFS, M2 — Instalador cria a fundação íntegra, M4 — Atualizador cria ponto de volta antes de risco e M5 — Guardião usa datasets/snapshots das caixas. Alternativa rejeitada: tratar ZFS só como detalhe de atualização ou prometer incorruptibilidade/backup. Requisitos RF-78/RNF-22/RI-36/CU-20, risco R-19, circuitos 00/01/02/05/07/09.

**ZFS resiliente como grande diferencial (D39/RF-78):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.
```mermaid
flowchart LR
    G["Gravar"] --> N["Novo estado<br/>sem sobrescrever o bom"]
    N --> C{"Completou<br/>e conferiu?"}
    C -->|"sim"| A["Estado íntegro atual"]
    C -->|"energia caiu"| U["Último estado<br/>íntegro confirmado"]
    A --> P["Ponto de volta<br/>antes de risco"]
    P --> V["Voltar sem<br/>perder o cofre"]
```

**ADR-019 — Ambiente gráfico único e original (2026-12-29, D40):** M6 — Perfil KDE guarda tema, janelas, ícones, fontes, cores, login, menu e animações como peças versionadas da nossa camada sobre o KDE oficial Wayland; M1 — Configuração aplica o perfil por padrão e M2 — Instalador entrega a primeira entrada já com a identidade aprovada. Alternativas rejeitadas: ambiente gráfico próprio do zero (suporte eterno), tema copiado/adaptado de terceiro (risco de marca) e declarar visual pronto sem conceito aprovado e captura real. Requisitos RF-79/RNF-23/RI-37/CU-21, risco R-20, circuito 01.

**Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).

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

## ADR-020 — Atualização automática total e Debian na instalação (D42/RF-80)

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

## ADR-021 — Ícone discreto de atualização (D43/RF-81)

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

## ADR-022 — Ícone discreto também na atualização da VM Debian (D44/RF-82)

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

## ADR-023 — Debian enxuto na instalação (D45/RF-83)

**Debian enxuto na instalação, funcional e completo (D45/RF-83):** a VM Debian já vem junto na instalação (D42), mas **não é a ISO instaladora gigante do Debian** — é uma **base Debian mínima oficial, sem desktop**, já instalada e compactada. “Completo” significa base oficial com kernel, rede, segurança, `apt/dpkg` e acesso a todo o repositório Debian; **não** significa tudo pré-instalado. Referência medida na listagem das imagens cloud oficiais do Debian 13 amd64 datada de 2026-12-17: `genericcloud` em **217,88 MiB** (`tar.xz`) e `generic` em **307,40 MiB** (`tar.xz`) — ou seja, incremento inicial realista de **cerca de 220–330 MiB** na mídia, antes de otimização própria, sempre medido e publicado por entrega, nunca prometido de cabeça. A variante `generic` é o ponto de partida seguro por compatibilidade; `genericcloud`, menor, só entra se bootar e passar nos testes no bhyve. A base nasce **compartilhada e somente leitura** para todos os contêineres `.deb`, transportada compactada (por exemplo `tar.xz`, SquashFS ou EROFS, a provar na etapa física) e instalada em **disco virtual esparso sobre ZFS comprimido** (LZ4 por desempenho; zstd baixo/médio só se espaço mandar e o custo for medido): a VM enxerga espaço confortável, mas o disco só ocupa o que foi gravado. Cada programa guarda só a camada dele; **dependências entram sob demanda**, uma vez só e compartilhadas, da fonte oficial Debian, sem recomendações por padrão e com exceções testadas por programa quando uma recomendação for necessária à função. Cache de pacotes, logs e temporários são limpos automaticamente, descarte/`fstrim` periódico devolve blocos ao ZFS, pontos de volta de atualização expiram depois da prova e desinstalar devolve o espaço do contêiner. **Deduplicação ZFS não é padrão**: base compartilhada, clones e snapshots resolvem sem cobrar RAM/CPU da deduplicação. Limites honestos: programa pesado continua ocupando o espaço real das bibliotecas dele; dependência ainda não incluída precisa de internet na primeira instalação; incluir de fábrica um conjunto comum de bibliotecas gráficas/multimídia reduz esse risco ao preço de mídia um pouco maior; espaço inicial pequeno não garante espaço final — uso real é medido, limpo sozinho no que for seguro e mostrado em linguagem simples, com detalhe para suporte. Fontes conferidas em 2026-12-31: [listagem das imagens cloud do Debian 13](https://mirrors.ustc.edu.cn/debian-cdimage/cloud/trixie/latest), [wiki oficial de imagens cloud do Debian](https://wiki.debian.org/Cloud), [listagem oficial da mídia de instalação](https://cdimage.debian.org/mirror/cdimage/release/current/amd64/iso-cd/), [manual do apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) e [compressão no OpenZFS](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Data%20Storage/Compression.html). Nada implementado ainda.

Alternativas rejeitadas: baixar a base só no primeiro `.deb` (espera e falha offline da base, superado por D42), embutir a ISO instaladora/desktop Debian (mídia gigante sem necessidade), base duplicada por programa e deduplicação ZFS padrão (custo de RAM/CPU sem necessidade diante de base compartilhada/clones/snapshots).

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

## ADR-024 — Cinco decisões da home isolada (D46/RF-84)

**Cinco decisões da home isolada fechadas (D46/RF-84):** aprovado pelo criador em 2027-01-01, fechando as cinco decisões que estavam em aberto na home isolada. **1) Arrependimento de 30 dias:** ao fechar um programa sem guardar nada no cofre, a caixa temporária fica **lacrada por 30 dias** para arrependimento — reaberta só pelo Guardião, só para a pessoa escolher o que sincronizar — e depois é destruída de vez, liberando o espaço. **2) Privilégios por programa, como em celular:** na primeira vez que o programa usa um privilégio, o sistema pergunta em linguagem simples se aceita; o básico (rede e som) nasce liberado por padrão, e o sensível (microfone, câmera, área de transferência, pendrive e impressão) só passa com permissão da pessoa na hora, revogáveis, podendo dar e tirar privilégios depois, por programa e por conta. A identificação é **pelo uso real**: a tentativa é barrada antes de passar e o pedido aparece na primeira tentativa, pois programa de fora nem sempre declara tudo antes — nada passa em silêncio. **3) Limite de espaço flexível:** a caixa cresce conforme o programa precisa, sem teto fixo que quebre programa legítimo; se crescer demais, o sistema avisa em linguagem simples e a pessoa pode apertar ou soltar o limite por programa, sem apagar arquivo antigo por conta própria. **4) Pontos de volta de 30 dias:** a home permanente guarda pontos de volta dos **últimos 30 dias**; os mais antigos expiram sozinhos para não encher o disco, e voltar no tempo é só dentro daquela caixa, sem tocar no cofre nem no resto. **5) Programa que não funciona isolado:** primeiro ganha **home isolada permanente, por tempo indefinido** — mesma casa sempre, configurações e arquivos lá dentro, continuando sem enxergar o cofre nem o sistema; se nem assim funcionar, o sistema avisa em linguagem simples que será necessário usar **sem isolamento**, explica o risco e só instala assim com **permissão expressa** da pessoa, com **cancelar visível**, registro e ponto de volta — nunca em silêncio, nunca como plano B automático do Guardião. Detalhe: `docs/conceito/home-isolada.md` §11.4, circuitos 03/04, RF-84/RI-42/CU-26, ADR-024, risco R-25. Nada implementado ainda.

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
