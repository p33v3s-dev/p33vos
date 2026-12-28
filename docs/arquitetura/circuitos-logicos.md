# Circuitos lógicos do P4UOS — cada módulo, cada fluxo

> Visão de circuitos da [etapa 5](../etapas/etapa-05-projeto-logico.md):
> quem fala com quem, em que ordem, com que contrato — e o que **nunca**
> pode acontecer. Diagramas em Mermaid, versionados com o código.

## 1. Circuito geral (o sistema inteiro em um desenho)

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
    M3 --> M7["M7 Linux + lista honesta"]
    M5 --> H[("Home oficial — o cofre")]
    M5 --> C[("Homes isoladas<br/>cópia sem o sensível")]
    M7 --> B
```

Regra de ouro do circuito: **só o Guardião (M5) toca a home oficial**, e só
com escolha explícita do usuário. Todo o resto fala com a base apenas por
mecanismo oficial.

## 2. Circuito de boot e login (liga e entra)

```mermaid
sequenceDiagram
    participant F as Firmware UEFI
    participant B as Bootloader oficial
    participant K as Kernel oficial
    participant M1 as M1 Configuração
    participant M6 as M6 Login/Desktop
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
    M1->>M6: tela de login simples
    U->>M6: senha
    M6-->>U: desktop limpo, barra e relógio
```

## 3. Circuito da home isolada (Guardião)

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

## 4. Circuito de sincronização (a única porta do cofre)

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

## 5. Circuito do instalador (M2)

```mermaid
flowchart LR
    A["Idioma e teclado"] --> B["Disco<br/>aviso claro do que será apagado"]
    B --> C["Usuário e senha"]
    C --> D["Instala base oficial<br/>pelo caminho oficial"]
    D --> E["Aplica a camada<br/>M1 + M6 + M7 + programas"]
    E --> F["Reinicia no login<br/>do sistema instalado"]
    B -.->|cancelar antes de escrever| Z["Nada muda no disco"]
```

## 6. Circuito de atualização com volta atrás (M4)

```mermaid
flowchart TB
    A["Atualização disponível"] --> B["Registra estado anterior<br/>(ponto de volta)"]
    B --> C["Atualiza base e camada<br/>pelos canais oficiais"]
    C --> D{"Subiu e entrou?"}
    D -->|sim| E["Confirma e limpa o ponto antigo"]
    D -->|não| F["Volta atrás sozinho<br/>home oficial intacta"]
    F --> G["Avisa em linguagem simples<br/>e registra o motivo"]
```

## 7. Circuito Linux (M7 + lista honesta)

```mermaid
flowchart TB
    A["Usuário pede programa Linux na loja"] --> B{"Lista honesta"}
    B -->|funciona| C["Instala e abre isolado<br/>pelo Guardião"]
    B -->|ressalva| D["Explica a ressalva<br/>usuário decide"]
    B -->|não funciona| E["Barra com explicação<br/>nunca quebra depois"]
    B -->|não testado| F["Diz que não foi testado<br/>sem promessa"]
```

## 8. Contratos (resumo; detalhe na etapa 5)

| De → para | Contrato | Nunca pode |
|---|---|---|
| M6/M3 → M5 | abrir isolado / criar caixa | acessar a home oficial direto |
| M5 → home oficial | copiar só o aprovado | copiar sensível no nascimento |
| M2/M4 → M1 | aplicar camada (idempotente) | alterar binário da base |
| M3 → M7 | estado na lista honesta | prometer o que não foi provado |
| Qualquer → base | mecanismo oficial | patch em kernel/bootloader |

## 9. Fronteiras de viabilidade (matriz da etapa 4, §14)

```mermaid
flowchart LR
    FW["Firmware da máquina<br/>⛔ não controlamos"] --> BL["Bootloader oficial<br/>⚠️ só configuração"]
    BL --> BASE["Kernel + base oficiais<br/>⛔ não alterar"]
    BASE --> CAMADA["Nossa camada M1–M7<br/>✅ instalador, login, KDE,<br/>loja, Guardião, Linux configurado"]
    CAMADA -.->|"limite declarado:<br/>hardware, Linux parcial,<br/>Secure Boot"| AVISO["Aviso honesto ao usuário<br/>antes, nunca depois"]
```

Contrato novo que sai da matriz de viabilidade: **toda linha ⚠️/⛔ tem um
aviso correspondente antes do ponto de não retorno** (instalador avisa
hardware/Secure Boot antes de apagar disco; loja avisa Linux antes de
instalar; atualizador cria ponto de volta antes de atualizar). Limite que
só aparece depois é defeito do circuito, não do usuário.
