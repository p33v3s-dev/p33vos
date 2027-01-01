# Circuito da home isolada — M5, Guardião

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** cada programa vive na sua caixa e só encontra seus arquivos pela porta oficial do Guardião.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> Estados da caixa de cada programa, do nascimento à destruição.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Cada programa roda com home isolada própria, sem enxergar a home real —
e a pessoa também só leva arquivo para o programa (e traz de volta)
escolhendo explicitamente. A caixa **nasce como cópia da estrutura** da
home principal (pastas, configurações comuns, fontes, tema, idioma) **sem
o sensível** — documentos, fotos, senhas, chaves, histórico e arquivos
pessoais nunca copiam por padrão, por lista segura de fábrica ajustável
(na dúvida, não copia). Cópia de verdade, não atalho nem espelho vivo.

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


## Diagrama de estados

```mermaid
stateDiagram-v2
    [*] --> Nascendo: primeira abertura do programa
    Nascendo --> Isolada: cópia da estrutura sem o sensível
    Isolada --> Rodando: programa abre na caixa
    Rodando --> AguardandoEscolha: programa fecha / usuário pede
    AguardandoEscolha --> Sincronizando: usuário marca o que atravessa
    Sincronizando --> Isolada: travessia registrada no histórico
    AguardandoEscolha --> Destruida: temporária sem aprovar nada
    AguardandoEscolha --> Permanente: usuário marca permanente
    Isolada --> Permanente: usuário marca permanente
    Rodando --> AguardandoEscolha: travamento ou energia caiu
    Permanente --> AguardandoEscolha: fecha ou usuário pede
    Permanente --> Rodando: reabre como está
    Permanente --> Destruida: usuário manda destruir
    Destruida --> [*]
```

## Passo a passo

1. **Nascendo:** Guardião copia a estrutura sem o sensível, filtrando pela
   lista segura; ajuste da lista vale só para nascimentos seguintes.
2. **Isolada/Rodando:** programa abre na caixa e se sente em casa; escrita
   fica na cópia, nunca na home principal.
3. **AguardandoEscolha:** ao fechar, o sistema oferece sincronizar tudo ou
   parte antes de destruir — ver [sincronização](04-sincronizacao.md).
4. **Permanente:** por escolha do usuário, a caixa sobrevive a
   fechar/reabrir e a reiniciar, até ele mandar destruir.
5. **Destruida:** temporária sem aprovar nada some sem levar nada ao cofre.

## Falhas e volta atrás

Recuperação só pela porta oficial: sincronizar/restaurar passa pelo fluxo
visível ao usuário, nunca por atalho que fure o isolamento. O estado de
cada programa (temporário/permanente, o que será destruído) é explicado em
linguagem simples antes de confirmar. Travamento, fechamento forçado ou
queda de energia **não destroem em silêncio**: na próxima abertura, a caixa
volta a **AguardandoEscolha** para a pessoa decidir sincronizar, manter ou
destruir. Abrir o mesmo programa duas vezes usa a mesma caixa com uma só
instância escrevendo por vez (ou janelas da mesma instância), nunca duas
cópias divergindo. Atualizar o programa preserva a caixa permanente e a
identidade dela; desinstalar pergunta guardar arquivos antes de remover
programa e caixa. Caixa cheia ou disco sem espaço gera aviso simples e
bloqueia escrita nova sem apagar arquivo antigo por conta própria.
Privilégios por programa (D46): básico (rede e som) liberado por padrão;
sensível (microfone, câmera, área de transferência, pendrive e impressão)
só com permissão na primeira tentativa, revogável depois; programa que não
funciona sem um deles entra na lista honesta, sem furar a parede em silêncio.

## Contratos e o que nunca pode

- Nunca acesso à home real por padrão, atalho ou “conveniência” (RI-08).
- Nunca copiar o sensível no nascimento nem virar espelho vivo (RI-18).
- Nunca destruir sem oferecer sincronizar tudo/parte antes (RI-09).
- Detalhe completo em [`docs/conceito/home-isolada.md`](../conceito/home-isolada.md).

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-29…RF-35, RF-47; HI-RF-13; UC-07; CU-07, CU-08 | leitura da home real negada; caixa nova com estrutura e zero itens sensíveis marcados (HI-CA-14); temporária some sem sincronizar; permanente sobrevive a reiniciar |

## Sequência do nascimento da caixa

```mermaid
sequenceDiagram
    participant G as Guardião
    participant H as Home oficial (cofre)
    participant C as Caixa do programa
    G->>H: lê só a estrutura permitida
    Note over G: lista de sensíveis filtra<br/>documentos, fotos, senhas, chaves
    G->>C: copia estrutura sem o sensível
    C-->>G: programa roda só na caixa, sem admin
```

Defesa em camadas (D30/RF-74): a caixa do Guardião é a primeira muralha — vírus fica sem home oficial, sem admin e sem sistema; desinstalar remove contêiner e vírus junto. Isolamento não é antivírus.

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
