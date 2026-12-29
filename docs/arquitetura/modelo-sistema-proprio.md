# Fork suave (sistema derivado) com suporte do FreeBSD oficial

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o P4UOS é nosso, mas anda colado no FreeBSD oficial para a correção de segurança nunca ficar presa.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> Decisões **D24** (desenho) e **D27** (nome), aprovadas pelo criador em
> 2026-12-29. O P4UOS é um **fork suave (sistema derivado)**: cópia nossa,
> com identidade e mudanças complexas próprias, **sempre colada na base
> oficial do FreeBSD**. Correção de segurança e versão nova do fabricante
> são trazidas para dentro, nossas peças são reaplicadas e testadas, e o
> suporte do fabricante continua valendo — nunca nos afastamos até virar
> fork divergente com suporte eterno só nosso.

## Referência dos módulos (M1–M8) — o que é cada M

Sempre que um documento citar **M1, M2 … M8**, é um destes módulos da nossa camada. A primeira citação em cada documento vem com o nome junto — por exemplo, **M5 — Guardião** — e esta tabela é a referência completa:

| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |
|---|---|---|---|---|
| **M1** | **Camada de configuração** | ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta | [`src/m1-configuracao/`](../../src/m1-configuracao/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M2** | **Instalador gráfico** | telas guiadas que instalam o sistema (base por **pkgbase**) e criam a conta única comum | [`src/m2-instalador/`](../../src/m2-instalador/README.md) | [02 instalador](../circuitos/02-instalador.md) |
| **M3** | **Programas de fábrica** | poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial | [`src/m3-programas/`](../../src/m3-programas/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M4** | **Atualizador** | atualizar com um clique pelo **pkgbase**, com ponto de volta ZFS e volta atrás se algo der errado | [`src/m4-atualizador/`](../../src/m4-atualizador/README.md) | [05 atualização](../circuitos/05-atualizacao.md) |
| **M5** | **Guardião da home isolada** | criar a caixa isolada de cada programa e controlar a única porta do cofre (sincronização aprovada) | [`src/m5-guardiao/`](../../src/m5-guardiao/README.md) | [03 home isolada](../circuitos/03-home-isolada-guardiao.md) · [04 sincronização](../circuitos/04-sincronizacao.md) |
| **M6** | **Perfil KDE (desktop e login)** | desktop limpo em **sessão Wayland** (SDDM sob KWin Wayland), tela de login e janela de elevação com frase simples; **tema, janelas e ícones originais nossos** (D40); dois cliques abre | [`src/m6-perfil-kde/`](../../src/m6-perfil-kde/README.md) | [01 boot e login](../circuitos/01-boot-e-login.md) · [09 contas](../circuitos/09-contas-e-seguranca.md) |
| **M7** | **Linux por VM invisível** | programa Linux (.deb) com dois cliques, em contêiner isolado, sem a pessoa ver a engrenagem | [`src/m7-linux/`](../../src/m7-linux/README.md) | [06 Linux](../circuitos/06-linux.md) |
| **M8** | **Programas .exe/.msi por compatibilidade isolada** | programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; **Wayland direto por padrão**, Xwayland automático só se o programa exigir | [`src/m8-compatibilidade/`](../../src/m8-compatibilidade/README.md) | [08 compatibilidade](../circuitos/08-compatibilidade.md) |

## A ideia em linguagem simples

Pense no kernel oficial como o **motor lacrado do fabricante**. O P4UOS é
um carro próprio derivado dele — carroceria, painel, conforto, segurança e
experiência nossos — sem abrir o motor para reinventá-lo e sem se afastar
do fabricante: cada motor novo dele entra, nossas peças reaplicam e
testam. Mudança complexa mora, nesta ordem:

1. **Na camada por cima da base** — **M1 — Configuração** a **M8 — Wine
   invisível**: instalador, desktop, Guardião, compatibilidade, contas,
   atualização e experiência. Aqui a complexidade pode ser grande porque a
   peça é nossa, separada e reaplicável.
2. **Em módulo separado nas portas oficiais do kernel** — quando a mudança
   precisa conversar de perto com o kernel, ela vira módulo nosso carregável
   pela interface oficial, sem alterar o código-fonte oficial. Módulo não é
   promessa de compatibilidade eterna: a cada base nova ele é recompilado
   quando necessário e testado antes de publicar.
3. **Em pacote oficial ou contribuição ao fabricante** — o que for genérico
   deve subir para o FreeBSD. Se o fabricante aceitar, a peça vira oficial e
   sai da nossa manutenção para sempre.
4. **Em remendo mínimo isolado, só quando inevitável** — exceção rara, pequena,
   separada da base, inventariada e com dono, motivo, teste, prazo de revisão
   e plano de saída. Remendo espalhado, escondido ou crescente é proibido:
   isso é fork divergente disfarçado e para o trabalho para decisão do criador.

```mermaid
flowchart TB
    U["Pessoa usuária<br/>experiência P4UOS"] --> CAMADA["Camada própria M1–M8<br/>mudanças complexas nossas"]
    CAMADA --> MOD["Módulos separados nossos<br/>portas oficiais do kernel"]
    MOD --> K["Kernel e base FreeBSD oficiais<br/>motor do fabricante"]
    CAMADA --> K
    EXC["Exceção rara:<br/>remendo mínimo isolado"] -.->|"inventário + teste<br/>+ plano de saída"| K
    MOD -.->|"contribuir de volta"| FAB["Fabricante FreeBSD"]
    EXC -.->|"contribuir ou remover"| FAB
```

## Fork suave simples de implementar (D28)

O fork nasce **simples**: cópia nossa colada na base oficial, **poucas peças
nossas e bem separadas** e **sem mexer no kernel no começo** — cara,
instalador, desktop limpo, contas e home isolada por mecanismos oficiais.
Atualização oficial entra, as peças reaplicam, o teste automático roda e só
publica verde. Mudanças complexas entram depois, peça por peça, sem afastar
da base. A VM Linux do **M7 — Linux invisível** usa **só com Debian** (base
mínima oficial verificada, contêiner por programa `.deb`, dorme sem uso,
reconstrução crítica com ponto de volta); **outros formatos de pacote estão fora do
desenho inicial, sem promessa** (RF-73/RI-31).

## Como uma correção oficial chega

Correção de segurança oficial **não é reescrita por nós**. O caminho é trocar
a base pela versão oficial corrigida, reaplicar a camada e os módulos,
reaplicar somente os remendos excepcionais ainda justificados e provar tudo
antes de publicar. Se uma peça nossa não encaixar na base nova, corrige-se a
peça nossa — nunca se segura a correção oficial para proteger um remendo, e
nunca se publica combinação não testada.

```mermaid
sequenceDiagram
    participant F as Fabricante FreeBSD
    participant B as Build e testes automáticos
    participant M as M4 — Atualizador
    participant U as Pessoa usuária
    F->>B: base oficial nova ou correção de segurança
    B->>B: monta base nova + camada M1–M8 + módulos
    B->>B: reaplica só remendos excepcionais inventariados
    B->>B: roda testes de boot, circuitos e regressão
    alt tudo verde
        B->>M: publica atualização provada
        M->>U: um clique, ponto de volta ZFS antes
    else algo quebrou
        B->>B: corrige a peça nossa ou remove o remendo
        Note over B,M: nada publica vermelho
    end
```

## Onde cada mudança pode morar

```mermaid
flowchart TD
    A["Quero uma mudança complexa"] --> B{"Dá para fazer<br/>na camada M1–M8?"}
    B -->|sim| C["Faz na camada<br/>peça nossa reaplicável"]
    B -->|não| D{"Dá por módulo separado<br/>na porta oficial?"}
    D -->|sim| E["Módulo nosso<br/>recompilar/testar a cada base"]
    D -->|não| F{"É genérico e útil<br/>para todos?"}
    F -->|sim| G["Contribuir ao fabricante<br/>virar oficial"]
    F -->|não| H{"É inevitável<br/>para o P4UOS?"}
    H -->|sim| I["Remendo mínimo isolado<br/>inventário, dono, teste,<br/>revisão e plano de saída"]
    H -->|não| J["Não faz / declara limite<br/>nunca fork divergente disfarçado"]
```

## Regras que impedem o suporte eterno

- **Base oficial sempre identificável:** versão, fonte e hash registrados em
  [`versoes.md`](../../versoes.md); inventário separa base, camada, módulos e
  remendos excepcionais.
- **Nenhuma divergência silenciosa:** qualquer diferença em relação à base
  oficial aparece no inventário. Se não está inventariada, não existe no
  produto.
- **Remendo tem ciclo de vida:** motivo, alternativa descartada, arquivos
  tocados, teste de regressão, responsável, data de revisão e condição para
  remover ou contribuir ao fabricante.
- **Teste automático a cada base nova:** montar, aplicar as peças, iniciar,
  exercitar os circuitos afetados e só publicar verde. Falha bloqueia a
  release; rollback continua sendo a última combinação provada.
- **Contribuição de volta é o destino preferido:** módulo ou remendo genérico
  vira proposta ao fabricante; aceito, deixa de ser manutenção nossa.
- **Limite de crescimento:** se os remendos começarem a crescer, a se espalhar
  ou a impedir a troca rápida da base, o modelo foi violado. Para, reporta ao
  criador e redesenha a peça — não se aceita suporte eterno por inércia.
- **Segurança manda no calendário:** correção oficial urgente tem caminho
  rápido de integração e teste; peça nossa incompatível é corrigida, desligada
  com aviso honesto ou removida, nunca vira motivo para ficar vulnerável.

## Donos e fronteiras

| Peça | Dono do suporte | Como atualiza |
|---|---|---|
| Kernel, bootloader e base oficiais | Fabricante FreeBSD | Trocar a base oficial e reaplicar nossas peças |
| Camada **M1 — Configuração** a **M8 — Compatibilidade isolada** | Projeto P4UOS | Release nossa, testada sobre a base fixada |
| Módulo separado nosso | Projeto P4UOS, até virar oficial | Recompilar/testar a cada base; contribuir quando genérico |
| Remendo excepcional | Projeto P4UOS, com prazo de revisão | Reaplicar/testar a cada base; remover ou contribuir |
| Programa de terceiros | Quem fez o programa | Canal oficial do programa, isolado pelo P4UOS |

## O que este modelo não autoriza

- Não autoriza afastar o fork suave da base oficial: nada de fork
  divergente, kernel próprio mantido em paralelo ou cópia velha da base
  recebendo correções nossas para sempre.
- Não autoriza remendo por conveniência, sem inventário ou sem teste.
- Não autoriza segurar atualização oficial porque uma peça nossa quebrou.
- Não transforma módulo separado em garantia automática: interface oficial
  reduz o acoplamento, mas cada base nova exige prova.
- Não muda a pausa atual: nada é implementado antes de estar tudo redondo e
  do “pode” do criador sobre as etapas 5–7.

## Rastreabilidade

| Decisão | Requisitos | Circuitos e módulos | Prova prevista |
|---|---|---|---|
| D24/D27 / D-23/D-26 | RN-12, RF-69, RF-70, RNF-20, RI-28 | [05 atualização](../circuitos/05-atualizacao.md), [07 contratos](../circuitos/07-contratos-e-fronteiras.md); **M1 — Configuração**, **M4 — Atualizador** | Troca simulada de base: inventário sem divergência silenciosa, peças reaplicadas, testes verdes ou publicação bloqueada; remendo excepcional com ciclo de vida completo |
> Portão D24/D27: **teste automático** a cada base nova; publicar só verde.
> Fork suave colado no oficial; afastamento é defeito que bloqueia release.

## Exemplo aplicado: bootloader amigável

O bootloader amigável segue os mesmos degraus: configuração/tema oficiais
primeiro, peça separada testada a cada base se não bastar e remendo mínimo
isolado só quando inevitável. Beleza nunca esconde recuperação: Esc,
detalhes, menu simples e voltar à versão anterior fazem parte do teste
automático de cada base nova.
