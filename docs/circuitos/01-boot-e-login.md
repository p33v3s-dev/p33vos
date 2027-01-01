# Circuito de boot e login — liga e entra (M1, Configuração · M6, Perfil KDE)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** ligou, abriu bonito e entrou — sem log na cara, com Esc para quem quer ver os detalhes.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Do botão de ligar ao desktop limpo, sem log na tela e com Esc para detalhes.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Ligar mostra só o logo animado em arte própria; **Esc** mostra as
mensagens reais de boot e Esc de novo volta ao logo; depois, login gráfico
simples (**SDDM sob KWin Wayland**) e desktop KDE limpo em **sessão
Wayland** — o Plasma 6.8.4 dos pacotes oficiais é exclusivo Wayland
(D23/RF-68); programa X11 antigo roda via Xwayland. É o **bootloader amigável (D25)**: cara nossa sobre o bootloader oficial,
com menu simples no Esc e passagem limpa ao login. Configuração oficial
primeiro; peça separada testada a cada base se não bastar; remendo só
mínimo isolado inevitável pela exceção D24 — nunca fork divergente.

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
sequenceDiagram
    participant F as Firmware UEFI
    participant B as Bootloader amigável (oficial + cara nossa)
    participant K as Kernel oficial
    participant M1 as M1 Configuração
    participant M6 as M6 Login SDDM/KWin Wayland e Desktop Wayland
    participant U as Usuário
    F->>B: carrega o bootloader oficial
    B->>K: entrega a máquina (sem remendo nosso)
    K->>M1: serviços da base sobem
    M1-->>U: logo animado, sem log na tela
    opt Usuário aperta Esc
        M1-->>U: mensagens reais de boot
        U->>M1: Esc de novo
        M1-->>U: volta ao logo
    end
    M1->>M6: tela de login simples (SDDM sob KWin Wayland)
    U->>M6: senha
    M6-->>U: desktop limpo Wayland, barra e relógio
```

## Passo a passo

1. Firmware da máquina entrega ao bootloader oficial — essa tela inicial
   é do hardware, fora do nosso controle (fronteira declarada).
2. Bootloader oficial, configurado por nós (silencioso, logo, tempo),
   entrega ao kernel oficial sem remendo.
3. Serviços da base sobem; nossa camada mostra logo animado, zero log.
4. Esc alterna para os detalhes reais e volta — nunca Ctrl+Alt+Del, que
   o firmware intercepta.
5. Login gráfico simples (nome/foto + senha, arte própria, **SDDM sob
   KWin Wayland**) na **conta única comum** e desktop limpo em **sessão
   Wayland** com barra, menu e relógio — sem sessão X11 para prometer
   (Plasma 6.8 é só Wayland). Administrador
   só depois, com senha no momento certo (circuito
   [09](09-contas-e-seguranca.md)); `root` não entra direto.

## Falhas e volta atrás

Se a camada gráfica não subir, o caminho de recuperação é o detalhe com
Esc e o ponto de volta da atualização — nunca log cru como experiência
normal, nunca terminal exigido do usuário comum. Se não houver versão
anterior (primeira instalação), o menu oferece reparo pela mídia de
instalação/recuperação, sem prometer um ponto de volta inexistente.
Senha errada repetida tem espera crescente e mensagem simples, sem revelar
se o nome da conta existe; bloquear a tela não encerra programas nem caixas,
e voltar exige a mesma conta que bloqueou (ou troca de conta da família).

## Contratos e o que nunca pode

- Nunca log de inicialização visível no uso normal (RI-04).
- Nunca prometer esconder a tela do firmware (RI-19): a promessa vale da
  abertura da nossa camada em diante.
- Nenhum módulo altera binário de bootloader/kernel por caminho comum;
  configuração/tema oficiais primeiro, peça separada testada depois e
  remendo só pela exceção inventariada D24.
- Nunca prometer sessão X11: login/desktop são Wayland; X11 antigo via Xwayland; Wine em Wayland direto por padrão,
  Xwayland automático se exigir, provados na lista honesta (RI-27).

- **Esc tem dois momentos, sem confusão:** antes do kernel assumir, Esc abre
  o menu simples do bootloader amigável; durante a subida dos serviços, Esc
  alterna logo/detalhes. Nos dois casos, continuar é sempre alcançável por
  teclado e nenhuma escolha destrutiva é o padrão focado.
- **Primeira entrada após atualizar** só confirma a versão nova depois de
  login e desktop responderem; se isso não acontecer, o próximo boot oferece
  voltar à versão anterior (circuito 05), preservando cofre e caixas.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-07…RF-10, RF-68; UC-01, UC-08; CU-02, CU-03 | e2e no QEMU/painel gravado: zero log até o login, Esc alterna nos dois sentidos, sessão conferida como Wayland (SDDM/KWin), captura vs. conceito |

## Estados da abertura

```mermaid
stateDiagram-v2
    [*] --> Firmware: liga
    Firmware --> LogoAnimado: base oficial assume
    LogoAnimado --> Detalhes: Esc
    Detalhes --> LogoAnimado: Esc de novo
    LogoAnimado --> Login: sistema pronto
    Login --> Desktop: senha da conta única (sessão Wayland)
    Login --> Login: senha errada, tentar de novo
```

## Bootloader amigável (D25/RF-71)

![Bootloader amigável do P33VOS](../../assets/conceito/bootloader-amigavel-v2.png)

1. **Firmware primeiro:** a tela da máquina pode aparecer antes do P33VOS.
   Isso é limite declarado, nunca promessa escondida.
2. **Cara nossa sobre o oficial:** logo animada própria, fundo limpo,
   nenhum log no uso normal e nenhuma pergunta técnica.
3. **Esc mostra detalhes e menu simples**, navegável por teclado:
   **Continuar**, **Ver detalhes**, **Voltar à versão anterior** e
   **Desligar**. Esc de novo ou Continuar volta à abertura limpa.
4. **Recuperação visível:** voltar à versão anterior nunca some atrás da
   beleza; falha de boot cai em mensagem simples com esse caminho.
5. **Passagem limpa ao login:** sem piscar para texto técnico, sem menu
   oficial cru e sem quebrar a sessão Wayland do **M6 — Perfil KDE**.
6. **Construção do fork suave:** configuração/tema oficiais primeiro; se não
   bastarem, peça separada nossa testada a cada base nova; remendo só
   mínimo isolado inevitável, inventariado pela exceção D24.

```mermaid
flowchart TB
    F["Firmware da máquina<br/>limite declarado"] --> B["Bootloader amigável<br/>logo animada · silencioso"]
    B -->|"sem apertar nada"| K["Kernel oficial"] --> L["Login limpo<br/>SDDM sob KWin Wayland"]
    B -->|"Esc"| M["Menu simples<br/>Continuar · Detalhes<br/>Voltar versão · Desligar"]
    M -->|"Continuar"| K
    M -->|"Voltar versão"| R["Ambiente de boot anterior<br/>ponto de volta ZFS"] --> K
```

Rastreabilidade D25: RF-07, RF-08, RF-71, RI-19, RI-29; prova por boot
gravado em VM/hardware, Esc/menu/teclado, voltar versão e login limpo.

## ZFS resiliente neste circuito (D39/RF-78)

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

## Ambiente gráfico único e original neste circuito (D40/RF-79)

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

## Ícone discreto de atualização neste circuito (D43/RF-81)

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
