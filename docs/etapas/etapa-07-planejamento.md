# Etapa 7 — Planejamento e aprovação

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** a ordem de construção, entrega por entrega, só depois do “pode” do criador.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Governança e qualidade (D22/RF-66):** riscos, testes/portões, segurança/privacidade, acessibilidade/idiomas, suporte/manutenção, versionamento/releases/rollback e rastreabilidade completa em [`docs/governanca-e-qualidade/`](../governanca-e-qualidade/README.md) — padrão de grande empresa, nada inventado, limite honesto declarado.

> Metodologia P33V3S, etapa 7 de 12. Entradas: conceito
> ([etapa 4](etapa-04-projeto-conceitual.md)), desenho lógico
> ([etapa 5](etapa-05-projeto-logico.md)) e desenho físico
> ([etapa 6](etapa-06-projeto-fisico.md)). Saída: entregas pequenas, na ordem,
> cada uma com critério de aceite verificável — e a regra de ouro desta etapa:
> **só executar depois do "pode" do criador** sobre este plano. Aprovação vale
> para o escopo aprovado; dentro dele, ações acessórias executam sem perguntar
> de novo; decisão nova fora do escopo volta a perguntar.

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


## 1. Como as entregas funcionam

- **Entregas pequenas, uma de cada vez**, cada uma em branch curta
  (`feat/`, `fix/`, `docs/`, `refactor/`, `chore/`), merge só via PR com
  descrição, critério de aceite, CI verde e aprovação. `main` sagrada e
  sempre íntegra; nunca `push --force` nela.
- **Toda entrega que gera ISO** segue o mesmo ritual: compilar por completo →
  ISO no **painel de teste** para o criador testar de verdade (abrir, ver,
  parar, reiniciar — provado do jeito que ele usa) → captura real comparada
  com a imagem conceitual → só publica com o "pode" dele sobre o artefato
  testado.
- **Publicação** (quando aprovada): código-fonte + documentação + ISO como
  **asset da release com tag, sem compactar** (nunca no repositório, nunca em
  pasta de releases), com **SHA256** e **guia de teste**; SemVer + tag +
  release + CHANGELOG; mensagem do commit principal dizendo exatamente o que
  mudou; relatório listando código, documentação e artefato. Se quebrar,
  rollback imediato (revert ou última tag boa).
- **Documentação anda junto**, nunca "depois": manual, README com telas,
  mapa completo de pastas/arquivos, código comentado didaticamente e lista
  honesta atualizados na mesma entrega que muda o comportamento.
- **Sincronização com o repositório principal** P33V3S verificada a cada
  entrega: padrão que vale para todos os projetos sobe para o principal
  (mostrando antes, com aprovação); o específico fica aqui.

## 2. As entregas (MVP em diante)

### Entrega 0 — Fundação do projeto (sem ISO)

Criar a árvore de pastas da etapa 6 com README em cada pasta principal,
`versoes.md` com a versão da base oficial fixada com fonte e hash conferidos,
CI com conferência de links/documentação e o esqueleto do manual e do mapa do
projeto. **Aceite:** árvore confere com a etapa 6; versão fixada cita fonte
oficial e hash; CI verde; nada publicado sem o "pode".

### Entrega 1 — MVP: "liga e entra" (primeira ISO testável)

Base oficial + camada mínima (M1) + perfil KDE limpo (M6): boot silencioso
com logo em arte própria e **Esc** para detalhes, login simples (**SDDM sob
KWin Wayland**), desktop limpo em **sessão Wayland** (Plasma 6.8.4; D-22)
com barra/menu de programas/relógio e poucos ícones, programas selecionados
mínimos (arquivos, navegador). Ainda sem instalador gráfico final: a ISO sobe
para experimentar (modo ao vivo/de teste, com login de demonstração declarado
como demonstração). **Aceite:** circuito firmware → boot silencioso → login Wayland →
desktop Wayland provado no painel pelo criador (sessão conferida como
Wayland, nunca X11); Esc alterna detalhes e volta; captura
real lado a lado com a imagem conceitual; hash do kernel/bootloader igual ao
oficial registrado; SHA256 e guia de teste prontos. É o MVP: prova a tese
"FreeBSD oficial, em fork suave, simples para quem só quer usar" na tela.

### Entrega 2 — Instalador (M2)

Telas guiadas do UC-02 (idioma/teclado → disco com aviso claro → usuário e
senha → progresso → reiniciar no sistema instalado), instalando a base
oficial **por pkgbase** (método recomendado do fabricante; D-22/RF-67, com
ZFS/ambientes de boot por padrão) e depois a camada, já com **contas do
usuário comum (D-18)**: uma conta só
comum no dia a dia, elevação com senha só no momento certo e frase simples,
`root` trancado sem login direto. **Aceite:** instalar do zero no painel
(disco virtual) pelo caminho pkgbase e cair no login Wayland do sistema
instalado, sem terminal em
nenhum passo; cancelar antes da escrita não altera o disco; senha é a
definida pelo usuário, sem senha padrão em instalação real; dia a dia sem
admin, elevação só da ação e root recusado (RF-59…RF-62).

### Entrega 3 — Programas e atualizador, sem loja (M3 + M4)

Seleção enxuta de fábrica dos pacotes oficiais (M3, **sem loja/catálogo/
servidor/curadoria** — D-29) e atualizador automático total, sem senha pelo **pkgbase** (base e
programas pelo mesmo `pkg`; `freebsd-update` só transição registrada),
**ponto de volta ZFS antes**, aviso claro de reinício e **volta atrás**
provada (UC-09, D-22/RF-67). **Aceite:** programas de fábrica presentes dos pacotes oficiais e programa de teste instalado/removido
por dois cliques da fonte oficial, isolado, sem terminal nem loja; atualizar pelo pkgbase e, em teste forçado de
falha, voltar ao ponto ZFS sem perder a home real; nenhum binário da base
substituído (conferência de hash continua verde).

### Entrega 4 — Guardião (M5)

Pasta isolada por programa — nascendo como **cópia da estrutura da home real
sem o sensível** (lista segura de fábrica ajustável pelo usuário, ajuste de
27/12/2026; RF-47/HI-RF-13) —, abertura isolada a partir do desktop e
janela de sincronização nos dois sentidos (UC-07, tela 4 do conceito), com
histórico do que atravessou. Tecnologia de isolamento escolhida sobre mecanismo oficial
e registrada em ADR novo, com prova. **Aceite:** programa de teste tentando
ler a home real **não consegue** (teste e2e); caixa nova tem a estrutura da
home real e **zero** itens sensíveis marcados de teste (HI-CA-14); arquivo só atravessa marcado
pelo usuário, nos dois sentidos; histórico registra cada travessia; desenho
confere com `docs/conceito/home-isolada.md`.

### Entrega 5 — Linux invisível + lista honesta (M7)

VM invisível com base Debian (`.deb`) **mínima**,
**já vem junto na instalação, pronta de fábrica** e **compartilhada**
dormindo, contêiner isolado por aplicação, fluxo **super leigo** (janela
nome/desenho/botão **Instalar** → barra com frases de gente → **Pronto!**/
**Abrir agora**, ícone, zero jargão), desinstalar removendo o contêiner
**devolvendo o espaço** e perguntando guardar arquivos, terminais
avançados atrás de confirmação com ponto de volta, e **lista honesta**
publicada. **Aceite:** `.deb` de teste com dependência instalam e
abrem só pelo fluxo leigo; ISO com Debian pronto de fábrica (maior) e medições de leveza registradas
(RNF-15); contêiner não vê home oficial; desinstalar sem resto; terminais
e ponto de volta provados; lista confere com testes
(RF-48…RF-52, RF-58, RNF-15/RNF-16).

### Entrega 5.1 — Compatibilidade isolada + lista honesta (M8)

Wine escondido na camada e configurado de fábrica, dois cliques em
`.exe`/`.msi` instalando isolado no contêiner e criando ícone, janela em **Wayland direto por padrão** na sessão Wayland do
M6 — Perfil KDE, com **Xwayland automático só se o programa exigir**
(detecção na primeira abertura, escolha guardada no contêiner, reteste após
atualizar o Wine), nenhuma tela/erro do Wine para leigo,
mensagem simples antes quando não funcionar, **lista honesta** publicada
com **teste próprio de Wayland direto/Xwayland automático** (compartilhamento de tela, GPU e captura),
VM de sistema proprietário de terceiro só com licença do usuário (nunca distribuir material de fabricante de terceiro), terminal
avançado atrás de confirmação com ponto de volta. **Aceite:** `.exe`/`.msi`
de teste da lista instala e abre só com dois cliques sem mencionar Wine,
via Wayland direto/Xwayland automático provados; fora da lista barra antes; contêiner não vê home
oficial; desinstalar sem resto; inventário sem material do fabricante de terceiro
(RF-53…RF-57, RF-68).

### Entrega 6 — Polimento, nome e primeira release pública (se o criador decidir)

Varredura de simplicidade com usuário comum em mente, manual completo
revisado, todas as telas no README em captura real, hardware testado
documentado e — somente com checagem de colisão/marca e aprovação — o **nome
final** pelos critérios do `AGENTS.md`. **Aceite:** critérios das entregas
0–5.1 todos verdes na mesma ISO; documentação completa conferida (mapa com
cobertura total, links sem quebra); criador testou no painel e, se quiser, na
máquina dele, e disse "pode publicar".

Família opcional (contas/cofres separados, só a designada eleva — RF-63)
entra como melhoria pequena quando o criador aprovar, sem mudar a conta
única principal. **Empresa** (contas, regras, aprovação remota, cadastro
central, suporte registrado) fica **registrada como futuro** no circuito 09,
fora do escopo inicial: só vira entrega com decisão nova do criador.

Depois da entrega 6, o ritmo vira melhoria contínua em entregas pequenas do
mesmo tamanho: cada uma com critério de aceite, teste no painel, documentação
junto e publicação só com o "pode" — e retrospectiva de aprendizado (etapa
12) fechando cada ciclo.


```mermaid
flowchart LR
    E0["0 Fundação"] --> E1["1 MVP liga e entra"] --> E2["2 Instalador<br/>+ contas D-18"]
    E2 --> E3["3 Programas e atualizador"] --> E4["4 Guardião"] --> E5["5 Linux invisível"]
    E5 --> E51["5.1 compatibilidade isolada"] --> E6["6 Polimento e release<br/>se o criador decidir"]
    E6 -.-> FUT["Futuro: família opcional<br/>empresa só com decisão nova"]
```

### 2.1 Plano em partes (aprovado pelo criador em 2026-12-28)

O sistema é criado **em partes**, nesta ordem, sem se prender a dar suporte
a nada da base e mantendo o sistema operacional base **completo e oficial**:

| Parte | O que fazemos | O que NÃO fazemos | Suporte |
|-------|---------------|-------------------|---------|
| **1 — Instalador** | Instalador nosso (cara do zero, telas simples e guiado) sobre as ferramentas oficiais de instalação | Não reinventamos particionamento/formatação/cópia; o motor é oficial | Motor: fabricante. Cara/fluxo: nossa camada |
| **2 — Bootloader** | Apenas **configurar** o bootloader oficial: boot silencioso, logo, tempo de espera, **Esc** para detalhes | Não modificar, não recompilar, não trocar o bootloader | Fabricante |
| **3 — Kernel** | **Configurar/ligar** recursos oficiais e, quando necessário, **módulo separado nas portas oficiais**; remendo mínimo isolado só quando inevitável (D-23) | Não virar fork; sem remendo espalhado, sem cópia divergente | Base: fabricante. Módulo/remendo excepcional: projeto, com plano de saída |

Regras do plano em partes:

- **Base completa e oficial sempre:** kernel, bootloader, drivers e sistema
  base são os do FreeBSD oficial; inventário prova a fronteira a cada entrega.
- **Sem suporte eterno à base:** problema da base é do fabricante; mudança
  complexa mora na camada/módulo separado, contribuição ao fabricante quando
  genérica e remendo mínimo isolado só quando inevitável (D-23).
- **Atualização:** trocar a base pela versão oficial nova **pelo pkgbase**
  (caminho principal; `freebsd-update` só transição), com ponto de volta
  ZFS antes, reaplicar camada/módulos/remendos justificados, rodar teste
  automático e publicar só verde; suporte do fabricante vem junto.
- **Cada parte é entrega pequena e testável**, com critério de aceite,
  teste no painel pelo criador, documentação junto e **volta atrás**
  (rollback para a última tag boa) se quebrar.
- A ordem instalador → bootloader (configuração) → kernel (configuração)
  organiza as entregas da seção 2; ela não autoriza implementar antes de
  estar tudo redondo e do "pode" do criador sobre as etapas 5–7.

## 3. Critérios de aceite gerais (valem para toda entrega)

1. **Fronteira da base provada:** inventário base/camada/módulos/remendos;
   hash oficial como regra e divergência só mínima inventariada (D-23).
2. **Circuito completo verde** no e2e da etapa 6, na parte que a entrega toca
   (e sem regredir o resto).
3. **Visual idêntico ao conceito:** captura real comparada com
   `assets/conceito/conceito-p33vos-v4.png`; arte em altíssima qualidade, sem corte, sem
   serrilhado, sem texto cortado; arte nova é arquivo novo com link no README.
4. **Simplicidade provada:** nenhum passo do caminho do usuário comum exige
   terminal, nome técnico de pacote ou conhecimento de partição; conta
   única comum no dia a dia e elevação só no momento certo (D-18).
5. **Documentação completa junto:** manual, README (telas, acesso de teste
   quando houver, o que faz/não faz, limitações), mapa de pastas/arquivos,
   código comentado didaticamente, CHANGELOG e lista honesta atualizados.
6. **Painel de teste provado de ponta a ponta** do jeito que o criador usa
   (abrir, ver, parar, reiniciar) e ISO testada por ele antes de publicar.
7. **Publicação completa e visível:** código + documentação + ISO (asset da
   release, sem compactar, com SHA256 e guia de teste); commit principal
   dizendo exatamente o que mudou; inventário e links conferidos.
8. **Sincronização verificada** com o repositório principal P33V3S e
   conferência de vazamento (nenhum dado pessoal, credencial ou nome do
   criador fora de onde ele autorizou) antes de qualquer publicação.

## 4. Riscos conhecidos e como o plano lida com eles

| Risco | Tratamento no plano |
|-------|---------------------|
| Hardware sem suporte na base oficial | Limite declarado desde o README; lista de hardware testado por release; nunca prometer driver que a base não tem. |
| Programa Linux importante não funcionar | Lista honesta desde a entrega 5; instalação por dois cliques barra com explicação; nunca prometer "roda tudo". |
| Home isolada complicar o uso | Janela de sincronização simples (tela 4 do conceito) e aceite de simplicidade na entrega 4; se complicar, redesenhar a tela, não furar a fronteira. |
| Perfil KDE quebrar ao atualizar o KDE | Perfil é configuração versionada, não fork (ADR-002); e2e confere o desktop Wayland a cada atualização. |
| Programa .exe/.msi estranhar Wayland direto ou exigir Xwayland (tela/GPU/captura) | Detecção automática, escolha no contêiner, reteste após atualizar o Wine e teste próprio na lista honesta do M8 antes de anunciar (RF-68/RF-76); limite dito antes, nunca surpresa. |
| Base fixada sair de suporte | Acompanhar datas oficiais (15.2 até 30/09/2027; série 15 até 31/12/2029), trocar a base pelo pkgbase registrada em `versoes.md`, com ponto de volta (RNF-19). |
| Nome final colidir com marca existente | Checagem de colisão/marca antes de apresentar nome como viável; provisório continua até fechar. |
| Empresa pesar no escopo inicial | D-18: foco no usuário comum; empresa só futuro registrado no circuito 09, entrega própria com decisão nova. |
| Escopo crescer e virar fork divergente disfarçado | Degraus de D-23, inventário e teste automático a cada base; remendo crescendo/espalhado ou segurando correção para e volta ao criador. |

## 5. O que falta para começar (decisões do criador)

1. ~~Ler e aprovar o conceitual~~ — **projeto conceitual atual aprovado
   pelo criador em 2027-01-01 (D48), só o conceitual; criação ainda
   não.** Falta o **"pode" separado** sobre as etapas 5–7, que é o que
   libera criar o sistema.
2. ~~Confirmar a ordem~~ — plano em partes aprovado em 2026-12-28 (seção 2.1): instalador → bootloader só configurado → kernel só configurado, base completa e oficial, sem suporte nosso à base.
3. ~~Fechar o nome final~~ — codinome histórico P4UOS em 2026-12-28; codinome forte atual **P33VOS** (D41, 2026-12-31) e nome oficial elegante em aberto, com checagem formal de marca antes de fechar.
4. ~~Autorizar criar o repositório próprio e publicar a especificação~~ —
   autorizado pelo criador em 2026-12-28, junto com o fechamento do codinome histórico P4UOS.

**Estado em 2027-01-01:** especificação completa publicada e **projeto
conceitual atual aprovado (D48), só o conceitual; criação ainda não**;
MVP "liga e entra" local gerado e bootado em QEMU, aguardando teste do
criador, sem release. Nenhuma entrega nova começa antes do **"pode"
separado** do criador sobre as etapas 5–7.

Parte 2 detalhada (D-24): bootloader amigável em entrega testável própria —
logo animada silenciosa, Esc/menu simples, recuperação visível, passagem
limpa ao login e firmware declarado; configuração oficial primeiro, peça
separada testada se não bastar. Não implementar antes do “pode” das etapas 5–7.

Entrega Linux inclui ciclo de vida D-25: origem oficial verificada, monitoramento de versão/correção crítica, reconstrução segura, migração e aviso simples; nunca VM velha vulnerável esquecida.

Defesa em camadas contra vírus (D30/RF-74) entra como critério de aceite das entregas de isolamento/contas/atualização: contenção, remoção inteira, volta ao ponto limpo e correção oficial rápida provados antes de publicar; sem promessa absoluta.

Porta do especialista (D38/RF-77) entra como critério de aceite das entregas de contas/segurança: usuário comum sem instalar na casca, mensagem clara com risco e cancelar visível, confirmação expressa, registro e ponto de volta provados antes de publicar; risco R-18 acompanhado.

## ZFS resiliente como critério de aceite (D39/RF-78)

**ZFS resiliente como grande diferencial (D39/RF-78):** o ZFS fica **ativo por padrão** como fundação de integridade do sistema: gravação transacional (copy-on-write) e somas de verificação conferem os dados, de modo que corrupção silenciosa seja detectada em vez de entregue como se estivesse boa; após **desligamentos bruscos repetidos**, o sistema deve acordar no **último estado íntegro confirmado**, sem tela de reparo nem pergunta técnica para a pessoa comum. **Pontos de volta** automáticos antes de atualização e de mudança arriscada permitem voltar ao estado limpo sem perder o cofre. Isso não é promessa absoluta: trabalho ainda não salvo por um programa pode se perder, falha física do disco pode exigir cópia de segurança externa e snapshot não substitui backup. Desempenho é critério, não enfeite: **compressão leve**, **cache inteligente** em memória, **verificação profunda em hora ociosa** e **desempenho medido e publicado por entrega**; proteção que custe velocidade perceptível deve ser ajustada e explicada, nunca escondida.

Entra desde a entrega do instalador e vale para toda entrega: nenhuma release publica sem prova de boot após desligamento brusco simulado, ponto de volta funcional e desempenho medido/publicado; regressão perceptível exige ajuste explicado antes do “pode”.

## Ambiente gráfico único e original como critério de aceite (D40/RF-79)

**Ambiente gráfico único e original (D40/RF-79):** por baixo continua o **KDE oficial** dos pacotes do fabricante, com suporte dele e sessão Wayland (D23); por cima, tudo nosso e criado do zero — **tema de janelas desenhado só para este projeto, ícones originais, fontes, cores, tela de login, menu de programas e animações** com identidade própria, diferente de tudo e super agradável para quem só quer usar. **Nada de copiar arte, ícone, nome ou marca de terceiro** (D14/D35): originalidade é desenho e proteção jurídica. O caminho é obrigatório: **conceito visual aprovado pelo criador tela por tela** (login, área de trabalho, janelas, menu de programas e ícones) **antes** de virar tema de verdade; depois, tema sobre o KDE oficial provado com **captura real** comparada ao conceito aprovado **antes de publicar** — visual nunca declarado pronto sem o veredito do criador e sem captura real. Acessibilidade faz parte da beleza: fonte legível/ampliável, contraste, nada só por cor e teclado nas telas principais (RNF-13/RNF-23).
Entra por entregas pequenas: primeiro o conceito visual tela por tela para o criador aprovar; depois tema/ícones sobre o KDE oficial com captura real comparada ao conceito; nenhuma entrega visual publica sem veredito do criador, acessibilidade conferida e desempenho medido.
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

## Atualização automática total como critério de aceite (D42/RF-80)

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
