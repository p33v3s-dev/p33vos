# Circuito da home isolada (M5 Guardião)

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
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
    Isolada --> Permanente: usuário marca permanente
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
linguagem simples antes de confirmar.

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
