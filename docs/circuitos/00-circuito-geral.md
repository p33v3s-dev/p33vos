# Circuito geral do P4UOS

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> O sistema inteiro em um desenho: módulos M1–M8, base oficial e o cofre.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Mostrar, em um único desenho, como o usuário, os módulos da nossa camada
(M1 configuração, M2 instalador, M3 loja, M4 atualizador, M5 Guardião,
M6 perfil KDE, M7 Linux, M8 Windows/Wine invisível) e a base FreeBSD oficial se relacionam — e onde
ficam as duas fronteiras sagradas: a **home oficial (o cofre)** e a
**base oficial intocada**.

## Diagrama

```mermaid
flowchart TB
    U["Usuário comum"] -->|dois cliques| M6["M6 Perfil KDE"]
    U -->|instala| M2["M2 Instalador"]
    U -->|um clique| M3["M3 Loja"]
    U -->|um clique| M4["M4 Atualizador"]
    M2 --> M1["M1 Configuração"]
    M4 --> M1
    M1 --> B["Base FreeBSD oficial intocada<br/>kernel + bootloader originais"]
    M6 --> M5["M5 Guardião"]
    M3 --> M5
    M3 --> M7["M7 Linux VM invisível<br/>Debian/Rocky + contêineres"]
    M6 --> M8["M8 Windows Wine invisível<br/>contêiner por aplicação"]
    M5 --> H[("Home oficial — o cofre")]
    M5 --> C[("Homes isoladas<br/>cópia sem o sensível")]
    M7 --> B
    M8 --> B
```

## Passo a passo (leitura do desenho)

1. O usuário só conversa com a nossa camada: desktop (M6), instalador
   (M2), loja (M3) e atualizador (M4) — sempre dois cliques / um clique,
   nunca terminal.
2. Instalador e atualizador não mexem na base diretamente: pedem ao M1,
   que aplica a camada por mecanismo oficial e de forma idempotente.
3. Programa nenhum abre sozinho na home real: M6 e M3 pedem ao M5
   Guardião, que cria/abre a home isolada do programa.
4. Programa Linux: dois cliques no .deb/.rpm (loja opcional) mostra janela
   simples nome/desenho/botão Instalar e, por trás, acorda a base mínima
   Debian/Rocky (baixada só no 1º uso da família) na VM invisível e instala
   no contêiner isolado; Pronto!/Abrir agora, zero jargão; lista honesta
   avisa limite antes.
5. Programa Windows: dois cliques no .exe/.msi e o Wine invisível (M8),
   configurado de fábrica, instala isolado no contêiner e cria ícone — sem
   nenhuma tela/erro do Wine para leigo; lista honesta avisa limite antes e
   VM Windows só com licença do usuário.
6. Contas (circuito 09): uma conta só, comum no dia a dia; administrador
   só com senha no momento certo e frase simples, poder acabando ao
   terminar a ação; `root` trancado e programa isolado sem admin.
7. A base oficial (kernel + bootloader originais) fica embaixo de tudo,
   intocada: suporte do fabricante continua valendo.

## Contratos e o que nunca pode

Regra de ouro do circuito: **só o Guardião (M5) toca a home oficial**, e só
com escolha explícita do usuário. Todo o resto fala com a base apenas por
mecanismo oficial. Detalhe em
[contratos e fronteiras](07-contratos-e-fronteiras.md).

## Circuitos filhos

[Boot e login](01-boot-e-login.md) · [Instalador](02-instalador.md) ·
[Home isolada / Guardião](03-home-isolada-guardiao.md) ·
[Sincronização](04-sincronizacao.md) · [Atualização](05-atualizacao.md) ·
[Linux](06-linux.md) · [Windows](08-windows.md) · [Contas e segurança](09-contas-e-seguranca.md)

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RN-01, RN-02 (base intocada); UC-01…UC-11; RF-59…RF-63 | hash kernel/bootloader igual ao oficial; e2e por circuito filho |

## Sequência de um dia comum

```mermaid
sequenceDiagram
    actor U as Usuário comum
    participant D as Desktop M6
    participant G as Guardião M5
    participant P as Programa isolado
    U->>D: liga, entra na conta única, dois cliques
    D->>G: abrir isolado
    G->>P: lança sem ver o cofre e sem admin
    P-->>U: programa aberto
    U->>G: sincroniza só o que aprovar
```
