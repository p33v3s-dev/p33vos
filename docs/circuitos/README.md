# Circuitos do P4UOS — parte dedicada

> Pedido do criador em 2026-12-28: **uma parte só para os circuitos do
> projeto**. Aqui fica cada circuito em documento próprio — quem fala com
> quem, em que ordem, com que contrato e o que **nunca** pode acontecer —
> com diagrama Mermaid versionado junto do código. O documento-mãe continua
> sendo a [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> esta pasta é a visão de circuitos, expandida do antigo
> `docs/arquitetura/circuitos-logicos.md` (caminho mantido como apontamento).

## Índice dos circuitos

| # | Circuito | O que ele garante |
|---|----------|-------------------|
| 00 | [Circuito geral](00-circuito-geral.md) | o sistema inteiro em um desenho; regra de ouro do cofre |
| 01 | [Boot e login](01-boot-e-login.md) | liga e entra: logo sem log, Esc mostra detalhes, login simples |
| 02 | [Instalador](02-instalador.md) | telas guiadas tipo Windows; cara nossa, motor oficial; aviso antes de apagar |
| 03 | [Home isolada / Guardião](03-home-isolada-guardiao.md) | estados da caixa: nasce cópia sem o sensível, roda isolada, temporária ou permanente |
| 04 | [Sincronização](04-sincronizacao.md) | a única porta do cofre: só atravessa o que o usuário aprovar, com histórico |
| 05 | [Atualização](05-atualizacao.md) | um clique, ponto de volta antes, volta atrás sozinho se não subir |
| 06 | [Linux](06-linux.md) | VM invisível leve (bases mínimas sob demanda), contêiner por aplicação, fluxo super leigo Instalar→Pronto!, loja opcional, terminais avançados |
| 07 | [Contratos e fronteiras](07-contratos-e-fronteiras.md) | contratos entre módulos, o que nunca pode, fronteiras de viabilidade |
| 08 | [Windows](08-windows.md) | Wine invisível configurado de fábrica, dois cliques em .exe/.msi, contêiner isolado, lista honesta, VM só com licença do usuário |
| 09 | [Contas e segurança](09-contas-e-seguranca.md) | usuário comum primeiro: uma conta só comum no dia a dia, elevação com senha só no momento certo, root trancado, programa sem admin; família opcional, empresa futuro |

```mermaid
flowchart TB
    G["00 Geral"] --> B["01 Boot e login"] --> C["09 Contas e segurança"]
    G --> I["02 Instalador"] --> C
    G --> H["03 Home isolada"] --> S["04 Sincronização"]
    G --> A["05 Atualização"]
    G --> L["06 Linux"] --> S
    G --> W["08 Windows"] --> S
    G --> K["07 Contratos e fronteiras"]
```

## Regras que todos os circuitos garantem

1. **Único caminho para a home oficial:** M5 Guardião, com aprovação do
   usuário item a item e histórico de cada travessia.
2. **Único caminho para a base:** mecanismo oficial (configuração, pacote,
   canal de atualização); nenhum módulo altera binário da base — kernel e
   bootloader oficiais intocados, sem suporte nosso à base.
3. **Falha segura:** atualização que não sobe volta atrás; programa Linux/Windows
   que não funciona é barrado antes, com explicação simples; caixa destruída sem
   aprovação não leva nada para o cofre.
4. **Idempotência:** aplicar a camada duas vezes dá o mesmo resultado
   (instalador e atualizador dependem disso).
5. **Sem senha guardada:** nenhum módulo armazena senha do usuário.
6. **Menor poder sempre:** conta comum no dia a dia, elevação só da ação
   aprovada com frase simples, `root` sem login direto e programa isolado
   sem admin (circuito 09).
7. **Aviso antes do ponto de não retorno:** toda linha ⚠️/⛔ da matriz de
   viabilidade tem aviso correspondente **antes** (hardware/Secure Boot
   antes de apagar disco; Linux antes de instalar; ponto de volta antes de
   atualizar). Limite que só aparece depois é defeito do circuito.

## Como ler

Cada documento segue o mesmo roteiro: propósito, diagrama, passo a passo,
contratos e o que nunca pode, falhas e volta atrás, e rastreabilidade
circuito → requisito/caso → prova. Requisitos e critérios de aceite na
[etapa 3](../etapas/etapa-03-requisitos.md); detalhe da home isolada em
[`docs/conceito/home-isolada.md`](../conceito/home-isolada.md); imagem do
circuito completo em
[`assets/conceito/circuito-completo.png`](../../assets/conceito/circuito-completo.png).
