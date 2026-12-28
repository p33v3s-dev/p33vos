# Circuito de sincronização

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> A única porta do cofre: só atravessa o que o usuário aprovar, item a item.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Arquivo só entra na home oficial (e só sai dela para um programa) quando o
usuário escolhe explicitamente, pela janela de sincronização do Guardião,
com histórico de cada travessia. É a única porta do cofre.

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
permite auditar o que entrou no cofre e quando; sincronizar por engano
continua responsabilidade visível do usuário, e a interface deixa isso
claro sem assustar.

## Contratos e o que nunca pode

- Nunca copiar sem aprovação item a item; nunca sincronizar em silêncio.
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
