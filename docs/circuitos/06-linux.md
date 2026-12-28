# Circuito Linux — VM invisível, .deb/.rpm com dois cliques (M7)

> Parte dedicada de circuitos do P4UOS — [índice de circuitos](README.md).
> Desenho aprovado pelo criador em 2026-12-28 (decisão D16 no `AGENTS.md`,
> D-15 na etapa 1). Documento-mãe: [etapa 5](../etapas/etapa-05-projeto-logico.md);
> requisitos RF-25…RF-28 e RF-48…RF-52 na [etapa 3](../etapas/etapa-03-requisitos.md);
> fronteiras na [matriz da etapa 4, §14](../etapas/etapa-04-projeto-conceitual.md).

## Propósito

Programa Linux roda sem a pessoa configurar nada e sem depender só do
Linuxulator: uma **máquina virtual invisível** guarda **duas bases
compartilhadas** — **Debian para `.deb`, Rocky para `.rpm`** — dormindo até
serem chamadas. **Cada aplicação vive em contêiner isolado** dentro da sua
base. Para quem não sabe informática: dois cliques no pacote, o sistema
resolve tudo por trás. Para usuário avançado: terminais específicos atrás de
confirmação. Kernel, bootloader e base FreeBSD oficiais intocados.

## Diagrama

```mermaid
flowchart TB
    A["Dois cliques num .deb ou .rpm<br/>(ou loja opcional)"] --> B{"Reconhece a família"}
    B -->|.deb| C["Acorda a base Debian<br/>na VM invisível"]
    B -->|.rpm| D["Acorda a base Rocky<br/>na VM invisível"]
    C --> E["Cria contêiner isolado<br/>da aplicação"]
    D --> E
    E --> F["Instala dependências dentro<br/>do contêiner (Java etc.)"]
    F --> G["Cria ícone e abre como<br/>programa comum"]
    G --> H["Desinstalar = remover<br/>o contêiner"]
    H --> I{"Guardar arquivos<br/>salvos?"}
    I -->|sim| J["Sincroniza aprovados<br/>para a home oficial"]
    I -->|não| K["Apaga tudo junto"]
```

## Passo a passo (pessoa leiga)

1. Dois cliques no `.deb` ou `.rpm` baixado. Nenhuma pergunta técnica.
2. O sistema reconhece a família e acorda só a base certa (Debian ou Rocky);
   a outra continua dormindo. A VM nunca aparece como VM.
3. Cria o contêiner isolado da aplicação e instala dentro dele tudo que ela
   pedir — Java, bibliotecas, o que for — sem sujar o resto do sistema.
4. Cria o ícone (área de trabalho/menu) e abre o programa como qualquer outro.
   A **loja é opcional**: serve para descobrir programa, não para conseguir
   instalar.
5. A aplicação não enxerga outras aplicações nem a home oficial; arquivo só
   atravessa pela sincronização aprovada (circuito 04).
6. **Desinstalar é remover o contêiner**: programa, dependências e sujeira
   somem juntos. Antes, pergunta simples: guardar os arquivos salvos ou
   apagar tudo?
7. Último programa Linux fechado: a base volta a dormir.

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

- Pacote quebrado ou necessidade impossível: explicação simples **antes** de
  bagunçar, sem erro técnico cru; nada fica instalado pela metade.
- Instalação interrompida: contêiner incompleto é removido ou restaurado do
  ponto de volta; o sistema continua usável.
- Limites honestos: disco das duas bases, memória da base acordada, primeira
  abertura pode demorar, GPU pesada/jogo e hardware especial sofrem.
  **Lista honesta** (funciona / ressalva / não funciona / não testado, com
  versão e data) continua obrigatória; nunca prometer "todo pacote do mundo".

## Contratos e o que nunca pode

- Nunca exigir terminal, loja ou conhecimento de informática da pessoa comum.
- Nunca instalar dependência fora do contêiner da aplicação.
- Nunca furar o cofre: contêiner e terminais não alcançam a home oficial.
- Nunca mexer em kernel/bootloader/base para "fazer caber" um pacote.

## Rastreabilidade

| Requisitos / casos | Prova prevista |
|---|---|
| RF-25…RF-28, RF-46, RF-48…RF-52; UC-06 | `.deb` e `.rpm` de teste com dependência instalam e abrem só com dois cliques; ícone criado; contêiner não vê home oficial nem vizinho; desinstalar remove sem resto perguntando guardar arquivos; terminais pedem confirmação e ponto de volta restaura; lista honesta confere com testes |
