# tests — testes

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../src/m1-configuracao/README.md) · [M2 — Instalador](../src/m2-instalador/README.md) · [M3 — Programas](../src/m3-programas/README.md) · [M4 — Atualizador](../src/m4-atualizador/README.md) · [M5 — Guardião](../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** como provar que cada promessa do projeto funciona de verdade.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Pirâmide: unitários, integração e ponta a ponta (boot no QEMU). Cada requisito com teste correspondente; rastreabilidade requisito→teste. Inclui, desde a conferência de premissas de 2026-12-29 (D23): instalar/atualizar por **pkgbase** com **ponto de volta ZFS** e volta atrás (RF-67), login **SDDM sob KWin Wayland** e desktop em **sessão Wayland** conferidos como Wayland, e programa X11 antigo via **Xwayland**; Wine em **Wayland direto por padrão**, com Xwayland automático só se o programa exigir com tela/GPU/captura na lista honesta (RF-68).

```mermaid
flowchart TB
    U["Unitários<br/>peças nossas"] --> I["Integração<br/>módulos conversando"]
    I --> E["Ponta a ponta na ISO<br/>como o usuário vive"]
    E --> C["Teste do criador<br/>painel e pode publicar"]
```

Qualidade, riscos, suporte, releases e rastreabilidade do projeto inteiro: [governança e qualidade](../docs/governanca-e-qualidade/qualidade-e-testes.md).

Bootloader amigável (D25/RF-71): boot gravado sem log normal, Esc/menu simples por teclado, voltar à versão anterior alcançável, passagem limpa ao login e firmware declarado; repetir a cada base nova.

Base Linux (D26/RF-72): simular nova versão, correção crítica e fim de suporte; provar origem verificada, reconstrução com volta atrás, migração de contêiner e aviso simples.

Defesa em camadas (D30/RF-74): instalar programa malicioso simulado como usuário leigo; provar contenção no contêiner, sem home oficial/admin/base, remoção inteira ao desinstalar, volta ao ponto limpo preservando o cofre e atualização oficial rápida simulada.

ZFS resiliente (D39/RF-78/RNF-22): desligamentos bruscos repetidos durante gravação/atualização, corrupção induzida detectada, volta ao ponto limpo preservando o cofre e desempenho medido/publicado por entrega.

Ambiente gráfico único e original (D40/RF-79/RNF-23): conceito aprovado tela por tela registrado; captura real de login/área de trabalho/janelas/menu/ícones comparada ao conceito; fonte ampliada, contraste, teclado e desempenho medido conferidos antes de publicar.

## Provas da atualização automática total (D42/RF-80)

**Atualização automática total e Debian já na instalação (D42/RF-80):** tudo atualiza **sozinho, sem senha, sem forçar e sem a pessoa precisar ver ou clicar** — **base FreeBSD oficial**, **programas oficiais instalados** e **VM Debian** — em **ciclos separados**, só de origem oficial verificada, com **ponto de volta** antes, teste e **falha voltando sozinha** com aviso simples depois. Quem executa é serviço do sistema com poder estreito e registrado, nunca programa de fora nem elevação aberta; reinício nunca é forçado no meio do trabalho — quando a troca exigir boot, ela é preparada e confirmada na próxima entrada natural. A **VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica**, para o primeiro `.deb` não esperar baixar; ISO/disco maiores são o limite honesto, medido por entrega. Se a Debian instalada estiver atrás de correção crítica, ela atualiza automaticamente em segundo plano e uso novo inseguro é barrado com frase simples até ficar segura.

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

## Prova do ícone discreto de atualização (D43/RF-81)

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
