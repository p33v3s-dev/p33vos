# Circuito do instalador (M2)

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Telas guiadas tipo Windows: cara nossa do zero, motor oficial por baixo.
> Documento-mãe: [etapa 5 — projeto lógico](../etapas/etapa-05-projeto-logico.md);
> requisitos em [etapa 3](../etapas/etapa-03-requisitos.md); fronteiras do
> possível na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Instalar só por interface gráfica, ritmo próximo/próximo/concluir, sem
terminal e sem pergunta técnica. O instalador é **programa nosso** sobre
ferramentas oficiais: particionar, formatar, copiar o sistema e configurar
o boot são operações do motor oficial — reinventá-las seria o caminho para
apagar o disco errado. Ao criar o usuário, já deixa a home oficial como
cofre e o Guardião configurado, sem a pessoa precisar saber que existe.

## Diagrama

```mermaid
flowchart LR
    A["Idioma e teclado"] --> B["Disco<br/>aviso claro do que será apagado"]
    B --> C["Usuário e senha"]
    C --> D["Instala base oficial<br/>pelo caminho oficial"]
    D --> E["Aplica a camada<br/>M1 + M6 + M7 + programas"]
    E --> F["Reinicia no login<br/>do sistema instalado"]
    B -.->|cancelar antes de escrever| Z["Nada muda no disco"]
```

## Passo a passo

1. Idioma/teclado e rede em linguagem simples — só o necessário.
2. Escolha do disco com **aviso antes de apagar**: qual disco e o que
   será perdido, confirmação clara; cancelar aqui não altera nada.
3. Avisos de fronteira antes do ponto de não retorno: hardware sem
   suporte conhecido e Secure Boot são avisados **antes** de concluir.
4. **Uma conta só** (nome e senha definidos pela pessoa, nunca senha
   guardada por nós): comum no dia a dia e autorizada a aprovar
   administrador só no momento certo; `root` nasce trancado, sem login
   direto (circuito [09](09-contas-e-seguranca.md)).
5. Base oficial instalada pelo caminho oficial; depois a camada aplicada
   de forma idempotente (M1 + M6 + M7 + programas selecionados).
6. Reinicia e cai na tela de login gráfica, pronta, sem pós-configuração.

## Falhas e volta atrás

Erro vira mensagem em linguagem simples, com detalhe técnico guardado para
quem quiser ver. Antes de escrever no disco, tudo é cancelável sem efeito.

## Contratos e o que nunca pode

- Nunca instalar por texto/terminal como caminho do usuário comum.
- Nunca apagar disco sem aviso e confirmação claros.
- Nunca alterar binário da base; instalar é pelo caminho oficial.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-01…RF-06, RF-24, RF-59, RF-61; UC-02, UC-11; CU-01, CU-14; avisos RI-19…RI-22, RI-25 | instalar em disco virtual do início ao login sem terminal; cancelar na tela do disco não altera o disco; capturas de todas as telas |

## Sequência da instalação

```mermaid
sequenceDiagram
    actor U as Pessoa
    participant I as Instalador nosso (cara)
    participant O as Ferramentas oficiais (motor)
    U->>I: idioma, disco, conta única e senha
    I-->>U: aviso antes de apagar, confirmar
    I->>O: particionar, copiar base oficial, configurar boot
    O-->>I: base pronta, root trancado
    I->>I: aplica camada e Guardião
    I-->>U: reinicia no login, pronto para usar
```
