# Circuito de sincronização — a porta do cofre (M5, Guardião)

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](README.md).

> [!TIP]
> **Em uma frase:** nada sai da caixa para o cofre sem você ver a lista e aprovar.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Parte dedicada de circuitos do P33VOS — [índice de circuitos](README.md).
> A única porta do cofre: só atravessa o que o usuário aprovar, item a item.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Arquivo só entra na home oficial (e só sai dela para um programa) quando o
usuário escolhe explicitamente, pela janela de sincronização do Guardião,
com histórico de cada travessia. É a única porta do cofre.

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
    participant U as Usuário
    participant M5 as M5 Guardião
    participant C as Home isolada
    participant H as Home oficial
    U->>M5: abrir sincronização do programa X
    M5->>C: lista o que mudou na caixa
    M5-->>U: janela com itens marcados/desmarcados
    U->>M5: aprova tudo, parte ou nada
    M5->>H: copia só o aprovado
    M5->>M5: registra no histórico (o quê, quando, sentido)
    M5-->>U: confirmação simples
```

## Passo a passo

1. Usuário abre a sincronização do programa (ou ela é oferecida ao fechar).
2. Guardião lista o que mudou na caixa, em linguagem simples.
3. Usuário marca tudo, parte ou nada — antes de qualquer destruição.
4. Só o aprovado é copiado para a home oficial; o resto fica na caixa
   (permanente) ou some com ela (temporária).
5. Cada travessia é registrada: o quê, quando e em que sentido.
6. Confirmação simples, sem termo técnico sem explicação.

## Falhas e volta atrás

Nada aprovado, nada atravessa — esse é o estado seguro padrão. O histórico
permite auditar o que entrou e saiu do cofre e quando; sincronizar por
engano continua responsabilidade visível do usuário, e a interface deixa
isso claro sem assustar. O mesmo circuito vale nos dois sentidos: levar um
arquivo do cofre para o programa também é escolha explícita, copia só o
item aprovado e não transforma a pasta inteira em acesso permanente.

## Contratos e o que nunca pode

- Nunca copiar sem aprovação visível: item a item ou “tudo” marcado sobre a
  lista completa mostrada à pessoa; nunca sincronizar em silêncio.
- Conflito nunca sobrescreve calado: se o destino mudou desde a cópia, a
  janela mostra os dois lados e oferece manter o do cofre, trazer o da caixa
  como cópia com nome claro ou cancelar aquele item. Exclusão e renomeação
  são itens próprios da lista, nunca efeito escondido de “sincronizar”.
- Caminho é conferido antes de copiar: atalho/link que aponte para fora da
  caixa ou do cofre é recusado, e nome que tente escapar da pasta de destino
  não atravessa. Arquivo executável ou de origem desconhecida recebe aviso
  simples antes de entrar no cofre; aprovar continua sendo decisão da pessoa.
- Falha no meio não finge sucesso: cada item termina copiado e conferido ou
  fica marcado como não atravessado, com opção de tentar de novo; o histórico
  registra sucesso e falha separadamente.
- Nunca caminho alternativo que exponha a home real ao programa (RF-34).
- Sincronização não pede senha de novo e nenhum módulo guarda senha.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-30, RF-33…RF-35; UC-07; CU-07 | e2e: sincronizar só um de dois arquivos — só ele chega à home real; histórico confere nos dois sentidos |

## Decisão de cada arquivo

```mermaid
flowchart TB
    A["Arquivo na caixa ou no cofre"] --> B{"Pessoa marcou<br/>e aprovou?"}
    B -->|sim| C["Atravessa pela porta oficial<br/>com histórico"]
    B -->|não| D["Fica onde está<br/>nada atravessa escondido"]
    C --> E["Outro lado recebe a cópia"]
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
