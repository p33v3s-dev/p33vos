# Circuito de contas e segurança — usuário comum primeiro

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisão D19 no `AGENTS.md`,
> D-18 na etapa 1): **foco inicial no usuário comum**; família é opção e
> empresa é futuro registrado, fora do escopo inicial.
> Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-59…RF-63 na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

A pessoa usa **uma conta só para tudo**, como já conhece do Windows, sem
viver com poder de administrador aberto. Na instalação ela cria nome e
senha; no dia a dia a conta é **comum** — navegar, abrir programa e salvar
arquivo não mexem no sistema. Quando uma ação precisa de poder de
administrador, o sistema pede a senha **só naquele momento**, dizendo em
frase simples o que vai acontecer. Digitou, fez, e o poder acaba na hora.

## Diagrama

```mermaid
flowchart TB
    I["Instalador cria<br/>uma conta: nome + senha"] --> C["Conta comum<br/>uso diário sem poder admin"]
    C --> U["Usar: dois cliques,<br/>arquivos, programas isolados"]
    C --> A{"Ação precisa de<br/>administrador?"}
    A -->|não| U
    A -->|sim| P["Janela do sistema:<br/>frase simples + senha"]
    P -->|senha certa| E["Poder só para<br/>esta ação"]
    E --> F["Ação termina:<br/>poder acaba na hora"]
    F --> C
    P -->|cancelar / senha errada| C
    R["Root (chefe do sistema)<br/>trancado, sem login direto"] -.->|ninguém entra como chefe| C
    G["Programa isolado"] -.->|sem poder admin,<br/>não pede senha| P
```

## Passo a passo (pessoa comum)

1. **Instalação:** a pessoa cria **uma conta só** (nome e senha), sem
   precisar entender “administrador” e “comum”. Por trás, a conta nasce
   comum no dia a dia e autorizada a aprovar ações de administrador com a
   própria senha.
2. **Uso diário:** entrar, navegar, abrir programa e salvar arquivo
   acontecem **sem poder de administrador** e sem pedido de senha.
3. **Momento certo:** instalar para todos, atualizar o sistema ou mudar
   configuração do sistema abre uma janelinha **do sistema** com frase
   simples — por exemplo, “Para atualizar o sistema, digite sua senha” —
   e botões claros de confirmar e cancelar.
4. **Poder curto:** a senha libera **só aquela ação**. Terminou, o poder
   acaba; nada de sessão de administrador aberta esperando o próximo
   programa. Cancelar ou errar a senha não faz a ação e não quebra nada.
5. **Programa nunca manda:** programa isolado roda **sem poder de
   administrador**, não desenha a janela de senha e não pede elevação por
   conta própria. Quem pergunta é sempre o sistema, fora do alcance dele.

## Root trancado

O usuário chefe do FreeBSD (`root`) fica **trancado, sem login direto** —
nem na tela gráfica, nem em terminal comum, nem de longe pela rede. Ninguém
entra como chefe, nem por engano. Recuperação de emergência é caminho
guiado e registrado do sistema (instalador/mídia de recuperação e ponto de
volta), nunca “entrar como root” no uso normal.

## Família (opcional)

Quem quiser pode criar **contas separadas para a família**, cada uma com
seu cofre: uma pessoa não enxerga os arquivos da outra e programa continua
isolado. Só a conta designada aprova administrador; as demais são comuns
sem elevação. É opção de casa, não obrigação — a conta única continua o
caminho principal.

## Empresa: futuro registrado, fora do escopo inicial

Registrado para não se perder, **sem pesar no desenho de agora**: conta de
cada funcionário com cofre separado; regras da empresa (programas, pacote
de fora, rede, pendrive, impressão) definidas uma vez; aprovação de
administrador pelo setor de informática, inclusive remota; cadastro
central opcional para criar/desligar acesso em um lugar só; suporte pelo
terminal específico atrás de confirmação, com registro, sem abrir o cofre
pessoal; máquina compartilhada sem rastro entre pessoas. Nada disso entra
no escopo inicial nem complica a conta única do usuário comum; quando for
a vez, entra como decisão e entrega próprias, aprovadas pelo criador.

## Falhas e volta atrás

- Senha errada ou cancelar: a ação não acontece, o sistema segue comum e
  usável, sem castigo nem tela técnica.
- Programa pedindo poder: recusado por desenho — ele não tem canal para
  pedir elevação nem para fingir a janela do sistema.
- Esqueceu a senha: recuperação guiada pela porta oficial, sem atalho que
  entregue a máquina a quem estiver na frente dela; o limite é declarado
  no manual, sem promessa milagrosa.
- Limite honesto: conta comum + elevação curta + isolamento reduzem o
  estrago, mas não são antivírus nem cofre absoluto — senha fraca e
  aprovação sem ler continuam risco, e a janela precisa deixar isso claro
  sem assustar.

## Contratos e o que nunca pode

- Nunca conta de administrador aberta no dia a dia, nem elevação silenciosa
  ou permanente.
- Nunca login direto como `root` no uso normal.
- Nunca programa isolado com poder de administrador, desenhando pedido de
  senha ou alcançando a home oficial.
- Nunca empresa complicando o escopo inicial do usuário comum.
- Nunca guardar a senha da pessoa: quem confere é o mecanismo oficial da
  base; nenhum módulo nosso armazena senha.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-59…RF-63; RNF-17; RI-25; UC-11; CU-14, CU-15 | instalar criando uma conta e usar sem senha no dia a dia; ação admin pede senha com frase simples e o poder acaba ao terminar; cancelar/senha errada não faz a ação; login direto como root recusado; programa isolado sem admin e sem canal de elevação; conta de família não vê cofre da outra nem eleva sem designação; escopo inicial sem telas de empresa |

## Sequência da elevação

```mermaid
sequenceDiagram
    actor U as Pessoa (conta comum)
    participant S as Janela do sistema
    participant A as Ação de administrador
    participant P as Programa isolado
    U->>S: pede ação do sistema
    S-->>U: frase simples do que vai acontecer
    alt senha certa
        U->>S: senha
        S->>A: libera só esta ação
        A-->>U: feito, poder acabou
    else cancelar ou errar
        S-->>U: nada foi feito
    end
    P--xS: sem admin, não finge este pedido
```
