# Circuito Linux — VM invisível, .deb/.rpm com dois cliques (M7)

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisões D16/D18 no `AGENTS.md`,
> D-15/D-17 na etapa 1). Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-25…RF-28, RF-48…RF-52, RF-58 e RNF-15/RNF-16 na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Programa Linux roda sem a pessoa configurar nada e sem depender só do
Linuxulator: uma **máquina virtual invisível** guarda **duas bases
compartilhadas** — **Debian para `.deb`, Rocky para `.rpm`** — dormindo até
serem chamadas. **Cada aplicação vive em contêiner isolado** dentro da sua
base. Para quem não sabe informática: dois cliques no pacote, o sistema
resolve tudo por trás. Para usuário avançado: terminais específicos atrás de
confirmação. Kernel, bootloader e base FreeBSD oficiais intocados.

**Estratégia de leveza (D18):** as bases são **mínimas** — só o essencial
para rodar programa, sem área de trabalho nem programas repetidos delas — e
**não vão na ISO**: cada uma é **baixada só no primeiro uso da sua família**
(o primeiro `.deb` traz a Debian, o primeiro `.rpm` traz a Rocky; quem nunca
usa pacote Linux nunca paga esse peso). A base é **compartilhada** por todos
os contêineres da família — dez programas não são dez sistemas, cada
aplicação guarda só o que é dela. Fechou o último programa da família, a
base **dorme e libera a memória**. O armazenamento usa **compressão e
deduplicação** (o que é igual guarda uma vez só), há **limpeza automática**
de cache e temporários, e **desinstalar devolve o espaço inteiro**.

## Diagrama

```mermaid
flowchart TB
    A["Dois cliques num .deb ou .rpm<br/>(ou loja opcional)"] --> A2["Janela simples: nome e desenho<br/>do programa + botão Instalar"]
    A2 --> B{"Reconhece a família<br/>(por trás, sem jargão)"}
    B -->|.deb| C["Acorda a base Debian<br/>na VM invisível"]
    B -->|.rpm| D["Acorda a base Rocky<br/>na VM invisível"]
    C --> E["Cria contêiner isolado<br/>da aplicação"]
    D --> E
    E --> F["Instala dependências dentro<br/>do contêiner (Java etc.)"]
    F --> G["Pronto! + botão Abrir agora<br/>ícone criado, abre como comum"]
    G --> H["Desinstalar = remover<br/>o contêiner"]
    H --> I{"Guardar arquivos<br/>salvos?"}
    I -->|sim| J["Sincroniza aprovados<br/>para a home oficial"]
    I -->|não| K["Apaga tudo junto"]
```

## Passo a passo (pessoa leiga)

1. Dois cliques no `.deb` ou `.rpm` baixado. Abre uma **janelinha simples**
   com o **nome e o desenho do programa** e um **botão grande: Instalar**.
   Nenhuma pergunta técnica.
2. A pessoa clica em **Instalar** e vê uma barrinha com **frases de gente**
   — “preparando”, “instalando”, “quase lá”. Por trás, o sistema reconhece
   a família e acorda só a base certa (Debian ou Rocky); a outra continua
   dormindo. Se é a **primeira vez daquela família**, a base mínima desce e
   se prepara nessa mesma barrinha amigável. A VM nunca aparece como VM.
3. Cria o contêiner isolado da aplicação e instala dentro dele tudo que ela
   pedir — Java, bibliotecas, o que for — sem sujar o resto do sistema.
4. No fim: **Pronto!**, com botão **Abrir agora**; o ícone já está na área de
   trabalho/menu e o programa abre como qualquer outro. A **loja é
   opcional**: serve para descobrir programa, não para conseguir instalar.
   **Nenhuma palavra técnica** aparece em nenhuma tela — nada de
   dependência, repositório, contêiner ou VM (RF-58/RNF-16).
5. A aplicação não enxerga outras aplicações nem a home oficial; arquivo só
   atravessa pela sincronização aprovada (circuito 04).
6. **Desinstalar é remover o contêiner**: programa, dependências e sujeira
   somem juntos e o **espaço inteiro volta**. Antes, pergunta simples:
   guardar os arquivos salvos ou apagar tudo?
7. Último programa da família fechado: a base **dorme e libera a memória**.

## Usuário avançado: terminais específicos

Atrás de confirmação explícita, nunca por acidente:

- **Terminal do sistema** — FreeBSD oficial, para suporte e curiosidade.
- **Terminal Debian** — dentro da base dos `.deb`.
- **Terminal Rocky** — dentro da base dos `.rpm`.
- **Terminal da aplicação** — dentro do contêiner de um programa, para
  investigar problema dele sem tocar no resto.

Proteções: terminal de contêiner/base **não alcança a home oficial**; existe
**ponto de volta** do contêiner para desfazer mexida de suporte sem
reinstalar nada.

## Falhas e volta atrás

- Pacote quebrado ou necessidade impossível: explicação **em linguagem
  simples antes** de bagunçar, dizendo o que fazer, **sem código de erro**;
  nada fica instalado pela metade.
- Instalação interrompida: contêiner incompleto é removido ou restaurado do
  ponto de volta; o sistema continua usável.
- Limites honestos, mitigados pela leveza (D18): disco só da base mínima da
  família usada, memória só da base acordada; primeira instalação da
  família pode demorar baixando a base, GPU pesada/jogo e hardware especial
  sofrem. Medições de disco/memória por release (RNF-15).
  **Lista honesta** (funciona / ressalva / não funciona / não testado, com
  versão e data) continua obrigatória; nunca prometer "todo pacote do mundo".

## Contratos e o que nunca pode

- Nunca exigir terminal, loja ou conhecimento de informática da pessoa comum.
- Nunca mostrar jargão (dependência, repositório, contêiner, VM) nem código
  de erro ao usuário super leigo; detalhe técnico só na porta avançada.
- Nunca encher a ISO/disco com bases completas ou duplicadas por aplicação,
  nem manter base acordada sem programa aberto (RNF-15/RI-24).
- Nunca instalar dependência fora do contêiner da aplicação.
- Nunca furar o cofre: contêiner e terminais não alcançam a home oficial.
- Nunca mexer em kernel/bootloader/base para "fazer caber" um pacote.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-25…RF-28, RF-46, RF-48…RF-52, RF-58, RNF-15, RNF-16; UC-06 | `.deb` e `.rpm` de teste com dependência instalam pelo fluxo Instalar → frases de gente → Pronto!/Abrir agora, zero jargão, ícone criado; ISO sem bases, base mínima só no 1º uso e compartilhada, dormindo sem gastar memória, desinstalar devolve o espaço (medições registradas); contêiner não vê home oficial nem vizinho; terminais pedem confirmação e ponto de volta restaura; lista honesta confere com testes |

## Sequência dos dois cliques

```mermaid
sequenceDiagram
    actor U as Pessoa leiga
    participant S as P4UOS
    participant B as Base Debian ou Rocky
    participant C as Contêiner da aplicação
    U->>S: dois cliques no pacote
    S-->>U: nome, desenho e botão Instalar
    U->>S: Instalar
    S->>B: acorda só a base certa (baixa na 1ª vez)
    B->>C: cria contêiner e instala dependências dentro
    S-->>U: Pronto! Abrir agora, ícone criado
```
