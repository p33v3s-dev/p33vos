# Contratos e fronteiras dos circuitos

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Quem pode falar com quem, o que nunca pode e onde a nossa camada termina.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Contratos entre módulos (resumo; detalhe na etapa 5)

| De → para | Contrato | Nunca pode |
|---|---|---|
| M6/M3 → M5 | abrir isolado / criar caixa | acessar a home oficial direto |
| M5 → home oficial | copiar só o aprovado | copiar sensível no nascimento |
| M2/M4 → M1 | aplicar camada (idempotente) | alterar binário da base |
| M3 → M7 | estado na lista honesta | prometer o que não foi provado |
| Desktop → M7 | dois cliques .deb/.rpm; janela leiga Instalar→Pronto!; base mínima sob demanda/compartilhada/dormindo | mostrar jargão/código de erro a leigo; duplicar base por aplicação; manter base acordada sem uso |
| Desktop → M8 | dois cliques .exe/.msi; estado na lista honesta Windows | mostrar tela/erro do Wine a leigo; distribuir Windows/Microsoft |
| M2/M1/M6 → contas | conta única comum; elevação só da ação com frase simples; root trancado | sessão admin aberta; login direto como root; programa pedindo senha |
| Qualquer → base | mecanismo oficial | patch em kernel/bootloader |

## Fronteiras de viabilidade (matriz da etapa 4, §14)

```mermaid
flowchart LR
    FW["Firmware da máquina<br/>⛔ não controlamos"] --> BL["Bootloader oficial<br/>⚠️ só configuração"]
    BL --> BASE["Kernel + base oficiais<br/>⛔ não alterar"]
    BASE --> CAMADA["Nossa camada M1–M8<br/>✅ instalador, login, KDE,<br/>loja opcional, Guardião, Linux VM invisível, Wine invisível"]
    CAMADA -.->|"limite declarado:<br/>hardware, Linux/Windows parcial,<br/>Secure Boot"| AVISO["Aviso honesto ao usuário<br/>antes, nunca depois"]
```

Contrato que sai da matriz de viabilidade: **toda linha ⚠️/⛔ tem um aviso
correspondente antes do ponto de não retorno** (instalador avisa
hardware/Secure Boot antes de apagar disco; loja avisa Linux/Windows antes de
instalar; atualizador cria ponto de volta antes de atualizar). Limite que
só aparece depois é defeito do circuito, não do usuário.

## Plano em partes aplicado aos circuitos

Parte 1 instalador nosso sobre ferramentas oficiais →
[circuito do instalador](02-instalador.md); Parte 2 bootloader apenas
configurado → [boot e login](01-boot-e-login.md); Parte 3 kernel apenas
configurado/ligando recursos oficiais → [Linux](06-linux.md) e
[home isolada](03-home-isolada-guardiao.md) e [Windows/Wine invisível](08-windows.md). Base completa e oficial,
sem suporte nosso à base; detalhe na etapa 7, seção 2.1.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RN-01, RN-02; RI-01, RI-02, RI-19…RI-25; ADR-001, ADR-009; RF-59…RF-63 | hash kernel/bootloader igual ao oficial; revisão de contratos a cada entrega |

## Quem pode pedir o quê

```mermaid
sequenceDiagram
    participant D as Desktop e loja
    participant G as Guardião
    participant S as Sistema (contas)
    participant P as Programa isolado
    D->>G: abrir isolado ou sincronizar aprovado
    D->>S: ação de administrador
    S-->>D: frase simples e senha só da ação
    P--xG: não acessa o cofre direto
    P--xS: não pede elevação
```
