# Home isolada por programa — o circuito completo

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** seus arquivos moram num cofre; cada programa recebe uma cópia da estrutura, sem o sensível.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

> **Status:** documento de conceito (desenho) do **P33VOS**. Nada aqui foi
> implementado ainda.
>
> **Data dos requisitos:** 24/12/2026, definidos pelo criador.
> **Ajuste de 27/12/2026:** a home isolada nasce como **cópia da estrutura da
> home principal sem o sensível** (seções 1.2, 3.1 e 11), ideia do criador
> aprovada para registro nesta data.
>
> **Onde se encaixa:** no próximo sistema baseado em FreeBSD, simples para quem só quer usar. Este documento desenha **um recurso** desse sistema:
> a **home isolada por programa**. Ele não desenha o sistema inteiro.

![Circuito da home isolada por programa: você e o programa só se encontram pela porta oficial do Guardião](../../assets/conceito/conceito-home-isolada.png)

*Figura 1 — O circuito inteiro em uma imagem: você, o Guardião, o programa, a
home isolada, a leitura liberada e o destino final. Nada entra nem sai sem
passar pelo Guardião e pela sua decisão.*

---

## 1. O conceito, em uma frase

**Cada programa, ao abrir, recebe uma "casa" (home) própria, temporária e
lacrada, que nasce como cópia da estrutura da sua home principal — mesmas
pastas e configurações comuns, sem nenhum arquivo sensível. Ele só enxerga
essa casa. Quando fecha, o sistema pergunta o que você quer guardar na sua
home oficial — e só o que você aprovar sai da caixa. O resto é destruído.**

### 1.1. A analogia: o quarto de hotel com cofre na recepção

Pense num hotel bem administrado:

- **Você** mora na sua casa de verdade: é a **home oficial**, onde ficam seus
  documentos, fotos e tudo o que importa.
- **Cada programa** é um hóspede. Ele **não entra na sua casa**. Ele recebe um
  **quarto de hotel** só dele: a **home isolada**. Dentro do quarto ele pode
  bagunçar, escrever, salvar arquivos — é o espaço dele.
- O quarto é entregue **mobiliado como a sua casa**: mesmas pastas,
  configurações comuns, fontes, tema e idioma — para o hóspede se sentir em
  casa e encontrar tudo onde espera. Mas é uma **cópia sem os seus segredos**:
  documentos, fotos, senhas, chaves, histórico e arquivos pessoais **não**
  vão para o quarto (seção 3.1).
- O hóspede **não enxerga os outros quartos nem a sua casa**. A parede é
  parede de verdade, não uma cortina: mesmo que ele tente, não alcança o que
  está fora.
- **Você também não entra no quarto** durante a hospedagem, no uso normal. Não
  é desconfiança de você: é que, se qualquer um pudesse entrar e sair livremente,
  a parede deixaria de proteger os dois lados. Um programa malicioso poderia
  deixar uma armadilha no quarto esperando você abrir a porta, e um programa
  honesto poderia ser atacado por outro mexendo nas coisas dele.
- Existe **uma única porta oficial**, com um funcionário na frente: o
  **Guardião do sistema**. É ele quem entrega a chave do quarto, aplica as
  regras que você definiu, e na saída mostra a lista do que o hóspede quer
  levar para a sua casa. **Você decide item por item, tudo, parte ou nada.**
- Se você quiser, o quarto vira **moradia permanente** daquele programa — mas
  continua lacrado do mesmo jeito, até você decidir o contrário.
- Se algo der errado (o hóspede sumiu, o hotel pegou fogo, você perdeu a
  chave), a recuperação também passa pela **recepção** — nunca arrombando a
  parede por fora.

### 1.2. Os princípios inegociáveis

Estes princípios vêm direto dos requisitos do criador. Qualquer decisão de
implementação que quebre um deles está errada, mesmo que seja mais fácil:

1. **Temporária por padrão.** Toda home isolada nasce temporária. Permanente é
   exceção que **você** escolhe, nunca o padrão silencioso.
2. **Todos os programas, sem exceção de cortesia.** Não existe "este programa é
   bonzinho, pode ver a home oficial". Todos enxergam apenas a própria home
   isolada. Se um programa precisar de algo de fora, pede permissão — e a
   permissão é sua.
3. **Dentro não enxerga fora.** De dentro da caixa, não se vê a home oficial,
   nem as caixas dos outros programas, nem o resto do sistema além do mínimo
   para o programa funcionar.
4. **Isolamento nos dois sentidos.** Nem a caixa enxerga fora, nem você enxerga
   dentro no uso normal. **Nada ataca ela e ela não ataca nada.**
5. **Uma única porta oficial: o Guardião.** Criar, abrir, sincronizar,
   recuperar e destruir passam por ele. Não há atalho, pasta escondida nem
   "jeitinho" pelo gerenciador de arquivos.
6. **Sincronizar é decisão sua, antes de destruir.** Ao fechar, o sistema
   pergunta se pode jogar os arquivos salvos na home oficial: **tudo, parte ou
   nada**. Nada sai sem aprovação, e nada é destruído antes de você decidir.
7. **Permanente continua isolada.** Definir uma home como permanente muda o
   tempo de vida, não o isolamento. Ela fica até você decidir o contrário.
8. **Sem mexer em bootloader nem kernel.** O recurso usa apenas mecanismos
   oficiais do FreeBSD, do jeito que o fabricante os oferece, para o suporte
   do fabricante continuar valendo (ver seção 6).
9. **Nasce cópia da estrutura, nunca cópia do sensível** (ajuste do criador,
   27/12/2026). A home isolada nasce como cópia da **estrutura** da home
   principal — pastas, configurações comuns, fontes, tema, idioma — para o
   programa encontrar o ambiente que espera. **Documentos, fotos, senhas,
   chaves, histórico e arquivos pessoais nunca copiam por padrão.** O que
   conta como sensível vem de uma **lista segura de fábrica, ajustável pelo
   usuário**; ajuste vale para os nascimentos seguintes e fica registrado,
   nunca muda em silêncio. Escrita do programa fica na cópia até a
   sincronização aprovada (princípio 6).

### 1.3. Glossário rápido

| Termo | O que significa aqui |
|---|---|
| **Home oficial** | A sua pasta pessoal de verdade, onde vivem documentos e fotos. Nenhum programa a enxerga diretamente. |
| **Home isolada** (a "caixa", o "quarto") | A home temporária (ou permanente, se você decidir) de **um** programa. É tudo o que ele enxerga. Nasce como cópia da estrutura da home principal, sem o sensível. |
| **Cópia da estrutura** | O nascimento da home isolada: pastas, configurações comuns, fontes, tema e idioma copiados da home principal, filtrados pela lista de sensíveis. É cópia de verdade, não atalho: escrever nela não toca a home oficial. |
| **Lista de sensíveis** | A lista segura de fábrica do que **nunca copia por padrão** para a caixa (documentos, fotos, senhas, chaves, histórico, arquivos pessoais), ajustável pelo usuário com registro. |
| **Guardião** | O componente do sistema que cria, lacra, abre, sincroniza, recupera e destrói as caixas. A única porta oficial. |
| **Leitura liberada** | Uma pasta da home oficial que você permitiu que um programa **leia** (sem escrever), entrando na caixa como somente leitura. |
| **Sincronizar** | Copiar, com a sua aprovação, arquivos da caixa para a home oficial (tudo ou parte), antes de a caixa ser destruída ou lacrada. |
| **Lacrar** | Fechar a caixa de forma que nem o programa (que já fechou) nem você (no uso normal) mexam nela; só o Guardião a reabre. |
| **Destruir** | Apagar a caixa e todo o conteúdo não sincronizado, de forma definitiva. |
| **Recuperar** | Trazer de volta, pela porta oficial, uma caixa ou arquivos dela após falha, travamento ou erro — sem quebrar o isolamento. |

---

## 2. Atores: quem participa do circuito

| Ator | Papel | O que pode | O que **não** pode |
|---|---|---|---|
| **Você** (o usuário) | Dono da home oficial e das decisões | Abrir programas; conceder/negar permissões; decidir sincronizar tudo, parte ou nada; tornar uma home permanente ou voltar atrás; pedir recuperação | Enxergar ou mexer dentro da caixa no uso normal; pular o Guardião |
| **O programa** | Hóspede da caixa | Trabalhar dentro da própria home isolada; ler o que você liberou como leitura; salvar arquivos lá dentro | Enxergar a home oficial, outras caixas ou o resto do sistema; escrever fora da caixa; decidir sozinho o que sai |
| **O Guardião** | A porta oficial e o síndico do prédio | Criar, lacrar, reabrir, sincronizar o aprovado, recuperar e destruir caixas; aplicar permissões e limites; registrar o que aconteceu | Decidir por você o que sai da caixa; mostrar o conteúdo da caixa fora do fluxo oficial |
| **O sistema (FreeBSD)** | A estrutura do prédio: paredes, fechaduras, encanamento | Fornecer os mecanismos oficiais de isolamento (seção 6) | — (é a base; não se mexe nela) |
| **Um programa malicioso** | O hóspede desonesto que o desenho precisa aguentar | Tentar escapar, espiar, encher o disco, deixar armadilha para a sincronização | Conseguir qualquer uma dessas coisas sem passar pelo Guardião e pela sua decisão (é o que os testes da seção 12 precisam provar) |

Repare num detalhe importante: **o Guardião não é um programa comum**. Ele é
parte do sistema, roda com privilégios que nenhum programa da caixa tem, e é o
único que conversa com os dois lados. Se o Guardião cair ou for comprometido, o
circuito inteiro perde o sentido — por isso ele deve ser pequeno, simples e
muito bem testado (ver limites honestos, seção 10).

---

## 3. O ciclo de vida completo

Cada home isolada vive este ciclo. As subseções seguem a ordem natural da vida
dela: **criar → abrir → permissões → trabalhar → fechar → sincronizar →
destruir**, com os caminhos especiais **permanente**, **recuperar** e
**emergência**.

### 3.1. Criar

1. Você clica para abrir um programa (ou o sistema o abre a seu pedido).
2. O Guardião verifica: este programa já tem uma home **permanente**? Se sim,
   ela é reaproveitada como está (seção 3.8) — a cópia da estrutura acontece
   no nascimento dela, não a cada abertura, para não apagar o que o programa
   já construiu lá dentro. Se não, nasce uma caixa **temporária nova como
   cópia da estrutura da home principal** (detalhe logo abaixo).
3. A caixa nasce **lacrada dos dois lados**: o programa ainda não entrou, você
   não enxerga dentro, e nenhum outro programa sabe que ela existe.
4. O Guardião registra a criação: qual programa, quando, temporária ou
   permanente, quais permissões valem. Esse registro é do sistema, não fica
   dentro da caixa (quem está dentro não pode adulterar a ata da recepção).

> **Por que nova a cada vez — mas não vazia?** Porque temporário de verdade
> não carrega sujeira da sessão anterior: nem configuração envenenada, nem
> arquivo esquecido, nem rastros de um uso para o outro. Se você quiser
> continuidade, é para isso que existe a opção permanente — escolhida por
> você, com nome e sobrenome. Mas caixa vazia demais faz programa honesto
> estranhar (não acha pastas, fontes nem configurações que ele espera) e até
> não funcionar isolado. A cópia da estrutura resolve isso sem abrir a porta
> do sensível: o programa se sente em casa, e a sua casa de verdade continua
> lacrada.

### 3.1.1. O que copia e o que nunca copia por padrão

A cópia é feita pelo Guardião, no nascimento da caixa, a partir da home
principal — e é **cópia de verdade, não atalho nem espelho vivo**: depois de
nascida, a caixa não enxerga a home principal, e tudo o que o programa
escrever fica na cópia até você aprovar a sincronização ao fechar (seção 3.6).

| Copia para a caixa | Nunca copia por padrão (lista de sensíveis) |
|---|---|
| Estrutura de pastas da home principal (os lugares que o programa espera encontrar) | Documentos e arquivos pessoais |
| Configurações comuns (as que não guardam segredo) | Fotos e mídia pessoal |
| Fontes instaladas para o usuário | Senhas e cofres de senhas |
| Tema e aparência | Chaves (SSH, GPG e afins) e certificados pessoais |
| Idioma e formatos regionais | Histórico (navegador, terminal, arquivos recentes) |

Regras da lista:

- A lista vem **segura de fábrica**: na dúvida entre copiar ou não, **não
  copia**. Configuração que mistura preferência comum com segredo (por
  exemplo, um arquivo que guarda tema **e** senha) é tratada como sensível
  até prova em contrário.
- Você pode **ajustar a lista** — tornar mais restritiva a qualquer momento, ou
  liberar uma categoria — numa tela simples do Guardião. Todo ajuste fica
  **registrado** (seção 3.1, passo 4) e vale para os **nascimentos
  seguintes**; caixa já nascida não muda retroativamente em silêncio.
- Ajustar a lista **não é** liberar a home oficial: mesmo liberando uma
  categoria, o programa recebe uma **cópia** dela no nascimento, nunca acesso
  direto à home principal (princípios 3 e 9).
- A leitura liberada (seção 3.3) continua existindo para o caso diferente:
  você apontar uma pasta específica para o programa **ler** durante o uso.
  Cópia da estrutura é o nascimento; leitura liberada é permissão sua,
  pasta por pasta.

### 3.2. Abrir (lançar o programa isolado)

1. O Guardião prepara o ambiente: a caixa montada como a home do programa, as
   pastas de leitura liberada já no lugar como somente leitura (seção 3.3), os
   limites de recursos aplicados.
2. Só então o programa é lançado, **já dentro da caixa**. Não existe um instante
   em que ele rode "solto" e depois seja preso: ele nasce preso, do primeiro
   segundo.
3. Para o programa, a caixa **é** o mundo: o caminho da home dele aponta para
   dentro da caixa, e não há caminho visível para fora.

### 3.3. Permissões de configuração

Permissão, aqui, é sempre **explícita, específica e revogável**. O padrão é
**não**: o que você não liberou, não entra.

| Permissão | O que significa | Padrão |
|---|---|---|
| **Pasta como leitura** | Você escolhe uma pasta da home oficial (ex.: "Fotos da viagem") e ela aparece dentro da caixa **somente para leitura**: o programa vê e abre os arquivos, mas não altera, não apaga, não cria nada ali — e não enxerga o resto da home oficial ao redor dela. | Negada; você libera pasta por pasta, programa por programa |
| **Escrita na temporária** | O programa escreve livremente **dentro da própria caixa** (salvar, criar pastas, arquivos de trabalho). É o quarto dele: pode bagunçar. | Permitida dentro da caixa; **proibida fora dela** |
| **Saída ao fechar** | Ao fechar, o sistema pergunta se pode jogar os arquivos salvos na home oficial. A pergunta mostra **o que** seria copiado e para **onde**, e você responde tudo, parte ou nada. | Perguntar sempre; nunca copiar em silêncio |

Regras que valem para todas as permissões:

- **Permissão é por programa e por caixa.** Liberar "Fotos" para o editor de
  imagens não libera para o navegador, nem para a próxima caixa temporária do
  mesmo editor, salvo se você transformar isso numa regra permanente consciente.
- **Leitura liberada não vira escrita disfarçada.** Se o programa quiser salvar
  uma versão editada de uma foto lida, ele salva **dentro da caixa**; a foto
  original na home oficial só muda se você aprovar na sincronização.
- **Revogar vale na hora.** Se você retirar uma permissão com o programa aberto,
  o Guardião aplica a retirada sem esperar o programa fechar (o como está na
  seção 6; se algum mecanismo só permitir revogar no próximo lançamento, isso
  precisa ser dito na tela, sem letra miúda — ver seção 10).

> **Fora do escopo desta etapa:** rede, área de transferência (copiar/colar
> entre programas), som, impressão, câmera, pendrive. Cada um desses é uma
> "porta" a mais na parede e exige decisão própria do criador antes de existir.
> **Nenhuma delas entra em silêncio** só porque "todo sistema tem". Enquanto não
> houver decisão, o desenho assume que não estão liberadas.

### 3.4. Trabalhar (o programa dentro da caixa)

Durante o uso, a experiência tem que ser **simples para quem só quer usar**: você abre,
usa, salva, sem pensar em caixa nenhuma. Por baixo:

- Tudo o que o programa salva vai para dentro da caixa — inclusive arquivos
  temporários, cache e configurações dele.
- Se ele tentar alcançar algo fora (outra pasta, outra caixa, arquivos do
  sistema além do mínimo), o acesso **não existe** do ponto de vista dele:
  não é um "acesso negado" que revela que há algo ali; é simplesmente não
  estar no mundo dele. (Revelar "existe, mas você não pode" já é vazar
  informação.)
- Limites de recursos seguram abusos: um programa não pode encher o disco
  inteiro nem travar a máquina dos outros (ver `rctl` na seção 6).
- Você, do lado de fora, vê o programa funcionando normalmente — mas **não vê
  dentro da caixa**: o gerenciador de arquivos não mostra a caixa como uma pasta
  comum para navegar.

### 3.5. Fechar

1. Você fecha o programa (ou ele fecha sozinho).
2. O Guardião espera o programa **terminar de verdade** — todos os processos
   dele, não só a janela. Enquanto houver processo vivo dentro da caixa, ela
   continua ocupada e nada é sincronizado nem destruído.
3. Com a caixa vazia de processos, o Guardião a **lacra** e faz o inventário:
   o que foi criado ou alterado lá dentro em relação ao nascimento da caixa.
4. Só então vem a pergunta da sincronização (seção 3.6). **Fechar o programa
   nunca destrói nada por conta própria.**

Se o programa travar e não fechar, o caminho é o de emergência (seção 3.10),
não o de apagar a caixa com ele dentro.

### 3.6. Sincronizar (tudo, parte ou nada — você decide)

Este é o momento mais importante do circuito: é a **única** hora em que algo
atravessa a parede, e atravessa **pela porta, com a sua assinatura**.

1. O Guardião mostra a lista do que pode sair: nome, tamanho, tipo e destino
   proposto na home oficial. Arquivos iguais aos que já existem fora não
   precisam de decisão; arquivos que **substituiriam** algo existente são
   destacados como substituição, nunca escondidos no meio da lista.
2. Você escolhe: **sincronizar tudo**, **sincronizar parte** (marca item por
   item) ou **não sincronizar nada**.
3. O Guardião copia **somente o aprovado**, para o destino aprovado, e confere
   a cópia (o arquivo que chegou é igual ao que saiu da caixa).
4. O que não foi aprovado **não sai** — e continua sujeito ao destino da caixa:
   destruição (temporária) ou permanência lacrada (permanente).

Cuidados obrigatórios neste passo (detalhes nas seções 9 e 10):

- **Arquivo sincronizado não vira programa executável por acidente.** Se saiu
  da caixa um arquivo com cara de executável ou script, ele chega na home
  oficial como arquivo comum, sem permissão de execução, e o Guardião avisa.
  Quem decide executar algo é você, depois, conscientemente.
- **Nada de caminho traiçoeiro.** Nomes que tentem apontar para fora do destino
  (atalhos, links, `../` disfarçado) são recusados ou neutralizados pelo
  Guardião, nunca seguidos cegamente.
- **Conflito não se resolve no escuro.** Se já existe um arquivo com o mesmo
  nome no destino, você escolhe: substituir, manter os dois ou pular. O padrão
  nunca é substituir em silêncio.

### 3.7. Destruir

1. Depois da sua decisão de sincronização (inclusive "nada"), a caixa
   **temporária é destruída**: todo o conteúdo não sincronizado some de forma
   definitiva.
2. Destruir é destruir mesmo: não vai para uma "lixeira da caixa" navegável,
   porque isso seria uma segunda porta. Se houver qualquer retenção para
   recuperação (seção 3.9), ela é lacrada, por tempo curto e definido, e só o
   Guardião a alcança — e isso precisa estar escrito na tela antes, não ser
   surpresa depois.
3. O Guardião registra a destruição (qual caixa, quando, o que foi sincronizado
   antes) e libera o espaço e os limites dela.

> **A ordem é sagrada: primeiro você decide, depois destrói.** Inverter essa
> ordem — destruir e depois perguntar — destruiria justamente a confiança que o
> recurso existe para criar.

### 3.8. Permanente (até você decidir o contrário)

1. Em qualquer momento (ao abrir, ao fechar ou nas configurações do programa),
   você pode definir: **"esta home é permanente"**.
2. A partir daí, aquela caixa **sobrevive ao fechar**: na próxima abertura, o
   programa encontra as coisas dele onde deixou — configurações, arquivos de
   trabalho, estado.
3. **O isolamento não muda em nada**: continua sem enxergar fora, você continua
   sem enxergar dentro no uso normal, e a saída para a home oficial continua
   sendo só pela sincronização aprovada.
4. A qualquer momento você pode **voltar atrás**: transformar a permanente em
   temporária (ela passa a ser destruída no próximo fechamento, após a pergunta
   de sincronização) ou mandá-la destruir de uma vez (também após decidir o que
   sincronizar).
5. Permanente não é "para sempre sem dono": o sistema mostra, num lugar só,
   **quais programas têm home permanente e quanto espaço cada uma ocupa**, para
   nenhuma caixa virar depósito esquecido.

### 3.9. Recuperar (pela porta oficial)

Recuperar é trazer algo de volta **sem quebrar a parede**. Os caminhos oficiais:

| Situação | Caminho de recuperação |
|---|---|
| Você fechou e sincronizou "nada", mas se arrependeu logo depois | Há retenção lacrada de **30 dias** (D46, seção 11.4): o Guardião reabre a caixa retida **só para você escolher o que sincronizar**, e destrói em seguida. Passados os 30 dias, não há o que recuperar — e a tela de destruição precisa ter dito isso antes. |
| O programa travou com trabalho não salvo | O Guardião encerra o programa (seção 3.10), lacra a caixa e oferece a sincronização do que estava lá dentro, como num fechamento normal. |
| A máquina desligou no meio (queda de energia, travamento do sistema) | Na próxima inicialização, o Guardião encontra as caixas que ficaram abertas, lacra todas e apresenta cada uma para você decidir: sincronizar, manter ou destruir. **Nenhuma é destruída automaticamente na inicialização.** |
| Uma home permanente ficou corrompida ou o programa não abre mais nela | O Guardião pode voltar a caixa a um estado anterior guardado (snapshot, seção 6) ou criar uma caixa nova e oferecer sincronizar os arquivos da antiga para a home oficial antes de destruí-la. |
| Você quer inspecionar o que há numa caixa (curiosidade legítima ou suporte) | Só pelo Guardião, numa tela oficial de inspeção que mostra a lista de arquivos — nunca montando a caixa como pasta comum no gerenciador de arquivos. Inspecionar não é editar: para tirar algo de lá, o caminho continua sendo sincronizar. |

A regra de ouro da recuperação: **ela usa a mesma porta de sempre**. Se um dia
existir um "modo de emergência" que monta a caixa direto na home oficial, o
isolamento dos dois sentidos acabou — porque todo programa malicioso vai
tentar convencer você (ou o sistema) a usar esse modo.

### 3.10. Emergência

Emergência é quando o circuito normal não consegue seguir: programa travado,
caixa cheia, Guardião interrompido, disco com problema. As respostas desenhadas:

1. **Programa travado / não fecha:** o Guardião oferece "encerrar agora". Ao
   encerrar à força, ele garante que **nenhum processo do programa sobrevive**
   fora da caixa, lacra a caixa e segue para a pergunta de sincronização. Você
   não perde o que estava salvo lá dentro só porque o programa travou.
2. **Caixa cheia (limite atingido):** o programa recebe o erro de "sem espaço"
   **dentro do mundo dele**, sem afetar o resto do sistema. O Guardião avisa
   você, mostrando qual programa encheu a caixa, e oferece sincronizar e
   destruir, aumentar o limite daquela caixa ou destruir direto (após a sua
   decisão sobre o conteúdo).
3. **Guardião interrompido no meio de uma operação** (ex.: caiu durante a
   sincronização): ao voltar, ele confere o registro do que já foi feito e
   **retoma ou desfaz** até um estado consistente — nunca deixa "metade
   sincronizado" sem te dizer exatamente o que atravessou e o que não atravessou.
4. **Falha de disco / caixa ilegível:** o Guardião isola o problema naquela
   caixa, avisa em linguagem simples o que foi perdido e o que está a salvo, e
   não deixa a falha derrubar as outras caixas nem a home oficial.
5. **Você precisa desligar a máquina agora:** o desligamento lacra as caixas
   abertas; o que não deu tempo de decidir volta como pergunta na próxima
   inicialização (seção 3.9), não como destruição silenciosa.

---

## 4. Estados e transições

Uma home isolada está sempre em **um** destes estados. Não existe estado
"mais ou menos isolada": ou a parede está de pé, ou a caixa não está em uso.

| Estado | Significado | Quem enxerga dentro? |
|---|---|---|
| **Inexistente** | Ainda não foi criada (ou já foi destruída). | Ninguém — não há caixa. |
| **Criada e lacrada** | Existe, vazia ou restaurada, esperando o programa abrir. | Só o Guardião. |
| **Em uso** | O programa está aberto, trabalhando dentro dela. | Só o programa (e o Guardião, para vigiar limites). |
| **Fechando** | O programa foi fechado e o Guardião espera todos os processos terminarem. | Só o Guardião. |
| **Aguardando decisão** | Lacrada, inventariada, esperando você decidir a sincronização. | Só o Guardião (mostra a lista, não abre a caixa). |
| **Sincronizando** | Copiando para a home oficial somente o que você aprovou. | Só o Guardião. |
| **Permanente lacrada** | Home permanente com o programa fechado, guardada para a próxima abertura. | Só o Guardião. |
| **Em recuperação** | Caixa reaberta pelo Guardião após falha, travamento ou arrependimento, só para você decidir o destino do conteúdo. | Só o Guardião (mostra a lista). |
| **Destruindo** | Apagando definitivamente o conteúdo não sincronizado. | Ninguém. |
| **Destruída** | Não existe mais; resta só o registro do Guardião. | Ninguém — não há caixa. |

### Transições permitidas

| De | Para | O que dispara | Quem decide |
|---|---|---|---|
| Inexistente | Criada e lacrada | Você abre o programa pela primeira vez (ou após destruição) | Você (ao abrir) |
| Criada e lacrada | Em uso | O Guardião lança o programa já dentro da caixa | Guardião (automático) |
| Permanente lacrada | Em uso | Você abre o programa de novo | Você (ao abrir) |
| Em uso | Fechando | Você fecha o programa, ou ele fecha sozinho, ou é encerrado em emergência | Você / programa / Guardião |
| Fechando | Aguardando decisão | Todos os processos terminaram; caixa lacrada e inventariada | Guardião (automático) |
| Aguardando decisão | Sincronizando | Você aprovou sincronizar tudo ou parte | **Você** |
| Aguardando decisão | Destruindo | Você aprovou não sincronizar nada (caixa temporária) | **Você** |
| Aguardando decisão | Permanente lacrada | Você decidiu tornar permanente (ou já era) e a sincronização, se houve, terminou | **Você** |
| Sincronizando | Destruindo | Cópia conferida e caixa é temporária | Guardião (após a sua decisão) |
| Sincronizando | Permanente lacrada | Cópia conferida e caixa é permanente | Guardião (após a sua decisão) |
| Em uso / Fechando / Aguardando decisão | Em recuperação | Travamento, queda de energia, falha do Guardião ou do disco | Guardião detecta; você decide o destino |
| Em recuperação | Sincronizando / Permanente lacrada / Destruindo | Você decide o destino do conteúdo recuperado | **Você** |
| Permanente lacrada | Destruindo | Você manda destruir (após decidir a sincronização) | **Você** |
| Destruindo | Destruída | Apagamento concluído e conferido | Guardião (automático) |

**Transições proibidas** (se acontecerem, é defeito grave, não "atalho"):

- Em uso → Destruída (destruir com o programa dentro);
- Aguardando decisão → Destruída sem a sua decisão registrada;
- Qualquer estado → "visível como pasta comum" na home oficial;
- Inexistente → Em uso sem passar pela criação lacrada do Guardião.

```mermaid
stateDiagram-v2
    [*] --> Inexistente
    Inexistente --> CriadaLacrada: você abre o programa
    CriadaLacrada --> EmUso: Guardião lança isolado
    PermanenteLacrada --> EmUso: você abre de novo
    EmUso --> Fechando: fechar / encerrar
    Fechando --> AguardandoDecisao: processos terminaram, inventário pronto
    AguardandoDecisao --> Sincronizando: você aprova tudo ou parte
    AguardandoDecisao --> Destruindo: você aprova nada (temporária)
    AguardandoDecisao --> PermanenteLacrada: você torna permanente
    Sincronizando --> Destruindo: cópia conferida (temporária)
    Sincronizando --> PermanenteLacrada: cópia conferida (permanente)
    EmUso --> EmRecuperacao: travamento / queda de energia
    Fechando --> EmRecuperacao: falha no fechamento
    AguardandoDecisao --> EmRecuperacao: falha antes da decisão
    EmRecuperacao --> Sincronizando: você decide sincronizar
    EmRecuperacao --> PermanenteLacrada: você decide manter
    EmRecuperacao --> Destruindo: você decide destruir
    PermanenteLacrada --> Destruindo: você manda destruir
    Destruindo --> Destruida: apagamento conferido
    Destruida --> [*]

    CriadaLacrada: Criada e lacrada
    EmUso: Em uso
    AguardandoDecisao: Aguardando decisão
    PermanenteLacrada: Permanente lacrada
    EmRecuperacao: Em recuperação
```

---

## 5. Fluxos passo a passo

### 5.1. Fluxo padrão — abrir, usar, fechar, decidir (temporária)

1. Você clica no programa.
2. O Guardião cria a caixa temporária lacrada e lança o programa dentro dela.
3. Você usa normalmente; tudo o que o programa salva fica na caixa.
4. Você fecha o programa.
5. O Guardião lacra a caixa, inventaria e pergunta: *"Este programa salvou
   estes arquivos. Posso jogar na sua home oficial?"* — com a lista e os destinos.
6. Você responde **tudo**, **parte** (marcando itens) ou **nada**.
7. O Guardião sincroniza só o aprovado, confere a cópia e destrói a caixa.
8. Fim: na home oficial está só o que você aprovou; o resto não existe mais.

### 5.2. Fluxo com leitura liberada

1. Você abre o editor de imagens e ele pede (ou você oferece antes) acesso de
   leitura à pasta "Fotos da viagem".
2. O Guardião mostra o pedido em linguagem simples: *"O editor quer ler a
   pasta 'Fotos da viagem'. Ele não poderá alterar nada nela. Permitir?"*
3. Você permite: a pasta aparece dentro da caixa **somente leitura**. O resto
   da home oficial continua invisível.
4. Você edita e salva: a versão editada nasce **dentro da caixa**, a foto
   original não muda.
5. Ao fechar, a pergunta de sincronização inclui a foto editada; você decide se
   ela vai para a home oficial (e se substitui a original ou vira arquivo novo).

### 5.3. Fluxo permanente

1. Você decide que o programa de e-mail (por exemplo) deve guardar as coisas
   dele entre uma abertura e outra: marca **"home permanente"** para ele.
2. Nas aberturas seguintes, ele encontra a caixa como deixou — sempre isolado.
3. Arquivos que você quer na home oficial (um anexo salvo, por exemplo) continuam
   saindo só pela sincronização aprovada, ao fechar ou quando você pedir pelo
   Guardião.
4. Um dia você volta atrás: desmarca a permanência. No próximo fechamento, após
   a pergunta de sincronização, a caixa é destruída como uma temporária comum.

### 5.4. Fluxo de recuperação após queda de energia

1. A energia cai com dois programas abertos.
2. A máquina volta; você entra na sua conta.
3. O Guardião avisa: *"Dois programas estavam abertos quando a energia caiu.
   As caixas deles estão lacradas e nada foi apagado. Quer ver o que havia
   dentro para decidir o que guardar?"*
4. Para cada caixa, você decide: sincronizar tudo, parte, manter como
   permanente ou destruir.
5. Nada foi destruído nem sincronizado sem você ver.

### 5.5. Fluxo de emergência — programa travado

1. O programa congela e não fecha.
2. O Guardião oferece **"Encerrar agora"** e explica: o que estava salvo na
   caixa não se perde; só o que o programa ainda não tinha salvo pode se perder
   (como em qualquer travamento).
3. Você confirma; o Guardião encerra todos os processos do programa, lacra a
   caixa e segue para a pergunta de sincronização normal.

---

## 6. Arquitetura de implementação (mecanismos oficiais do FreeBSD)

### 6.1. A regra de ouro da arquitetura

**Não se mexe em bootloader nem em kernel.** O recurso é construído **por cima**
do FreeBSD, usando os mecanismos oficiais que o próprio fabricante oferece e
documenta. Isso mantém o **suporte do fabricante** (atualizações, correções de
segurança, documentação) valendo para a base do sistema: quem mantém as paredes
é o FreeBSD; o nosso sistema constrói a recepção, as regras da casa e a
experiência simples para o usuário.

O único componente novo é o **Guardião**, um serviço do próprio sistema
(userland, fora do kernel), pequeno e com privilégio estritamente controlado,
mais a **interface** que conversa com você (perguntas de permissão e de
sincronização em linguagem simples).

```mermaid
flowchart TB
    subgraph Fora["Fora da caixa — o seu mundo"]
        Voce["Você"]
        HomeOficial["Home oficial<br/>documentos · fotos"]
        Interface["Interface simples<br/>perguntas e decisões"]
    end

    subgraph Sistema["Sistema — a porta oficial"]
        Guardiao["Guardião<br/>cria · lacra · sincroniza<br/>recupera · destrói"]
        Registro["Registro do Guardião<br/>quem, quando, o que saiu"]
    end

    subgraph Caixa["Dentro da caixa — o mundo do programa"]
        Programa["Programa<br/>só enxerga a própria home"]
        HomeIsolada["Home isolada<br/>temporária ou permanente"]
        Leitura["Pasta liberada<br/>somente leitura"]
    end

    Voce --> Interface
    Interface --> Guardiao
    Guardiao --> Registro
    Guardiao -->|lança isolado| Programa
    Programa -->|escreve só aqui| HomeIsolada
    Leitura -->|leitura, sem escrita| Programa
    Guardiao -->|cria e lacra| HomeIsolada
    Guardiao -->|sincroniza só o aprovado| HomeOficial
    HomeOficial -.->|só com a sua permissão| Leitura
```

### 6.2. Papel de cada mecanismo oficial

Nenhum mecanismo sozinho faz o circuito inteiro; é a **combinação** que fecha a
parede. Pense em camadas: se uma falhar, a próxima ainda segura.

| Mecanismo oficial | Papel no circuito | Analogia |
|---|---|---|
| **Jails** | A parede principal. Cada programa roda dentro de uma jail cuja raiz de arquivos é a caixa dele: de dentro, o "mundo" termina na parede da jail. É o mecanismo oficial do FreeBSD para isolar processos e o sistema de arquivos que eles enxergam. | As paredes e a porta do quarto |
| **Usuários dedicados** | Cada caixa roda com um usuário do sistema próprio, sem privilégios, diferente do seu usuário e dos outros programas. Mesmo que algo escape da jail, não é "você" perante o sistema de arquivos. | A chave do quarto não abre a sua casa |
| **ZFS datasets** | Cada home isolada é um dataset próprio: nasce, cresce com limite flexível (quota ajustável, D46), é destruída como uma unidade só, sem misturar com a home oficial nem com outras caixas. | O quarto como unidade: entrega e devolução inteiras |
| **ZFS snapshots** | Fotografias instantâneas do estado da caixa, guardadas pelo Guardião, para recuperação e para voltar uma permanente a um estado bom. Snapshot não é visível nem alcançável de dentro da caixa. | A foto do quarto na entrada, guardada na recepção |
| **`nullfs` somente leitura** | É assim que a pasta de leitura liberada entra na caixa: montada dentro dela com a opção de somente leitura, de modo que nem o programa nem um erro dele consigam escrever na pasta original. | A janela de vidro: vê, não toca |
| **Capsicum** | Onde o programa colaborar (ou onde o lançador conseguir aplicar), o modo de capacidades restringe ainda mais o que o processo pode fazer: ele só usa os acessos que recebeu explicitamente, sem poder abrir caminhos novos pelo nome. | Dentro do quarto, só as gavetas entregues na mão |
| **MAC (Mandatory Access Control)** | Políticas obrigatórias do sistema que valem mesmo contra processos que tentem contornar as permissões comuns: uma camada de regra "da casa" que nem o programa nem um usuário comum desligam. | O regulamento do prédio, acima da vontade do hóspede |
| **`rctl`** | Limites de recursos por caixa/programa (memória, processos, uso de disco via quota flexível do dataset, D46, etc.), para um programa não derrubar nem encher a máquina dos outros. | O disjuntor e o limite de bagagem do quarto |

### 6.3. Como as peças se encaixam, passo a passo técnico

1. **Criar:** o Guardião cria um dataset ZFS novo para a caixa (com quota flexível, D46),
   povoa a caixa com a **cópia da estrutura** da home principal filtrada pela
   lista de sensíveis (seção 3.1.1) — cópia comum de arquivos feita pelo
   Guardião, nunca montagem nem atalho para a home oficial —, cria/associa o
   usuário dedicado daquela caixa, tira o **snapshot de nascimento** (é ele
   que permite inventariar depois o que nasceu/mudou) e registra tudo,
   incluindo a versão da lista de sensíveis usada. Se for permanente já
   existente, reaproveita o dataset como está, sem recopiar por cima.
2. **Preparar permissões:** para cada pasta de leitura liberada, o Guardião
   monta a pasta dentro da caixa com `nullfs` em somente leitura. Sem permissão,
   sem montagem — a pasta simplesmente não existe no mundo do programa.
3. **Lançar:** o Guardião inicia a jail com raiz na caixa, usuário dedicado,
   limites `rctl` aplicados e, onde aplicável, Capsicum/MAC reforçando. O
   programa nasce dentro; nunca houve um instante solto.
4. **Trabalhar:** o programa escreve no dataset dele. A quota flexível acompanha o crescimento e avisa se crescer demais (D46);
   o `rctl` segura os demais recursos; a jail segura a visão de mundo.
5. **Fechar:** o Guardião aguarda o fim de todos os processos da jail, desmonta
   as leituras liberadas e lacra o dataset (ninguém monta aquilo fora do Guardião).
6. **Inventariar e perguntar:** comparando com o snapshot de nascimento (ou com
   o estado anterior, na permanente), o Guardião lista o que nasceu/mudou e
   apresenta a pergunta de sincronização.
7. **Sincronizar:** o Guardião — e só ele — copia o aprovado para a home
   oficial, neutralizando links e caminhos traiçoeiros, retirando permissão de
   execução do que veio da caixa e conferindo a cópia.
8. **Destruir ou guardar:** temporária → o dataset é destruído como unidade;
   permanente → fica lacrado, com snapshot do estado de fechamento, esperando a
   próxima abertura ou a sua ordem contrária.

### 6.4. Por que isso mantém o suporte do fabricante

- **Kernel e bootloader intactos:** nenhuma linha alterada na base; atualizações
  oficiais do FreeBSD entram sem conflito com o nosso recurso — pelo
  **pkgbase** (caminho recomendado do fabricante; D23), com ponto de volta
  ZFS antes, e o desktop em **sessão Wayland** (programa X11 via Xwayland
  testado na lista honesta).
- **Mecanismos documentados pelo fabricante:** jails, Capsicum, MAC, ZFS,
  `nullfs` e limites de recursos são recursos oficiais, com manual e handbook —
  não são truques nem desvios não suportados (fontes na seção 13).
- **O que é nosso é a experiência:** o Guardião, as perguntas em linguagem
  simples e as regras do circuito. Se um dia o FreeBSD melhorar um mecanismo,
  o circuito herda a melhoria trocando a peça, sem redesenhar a casa.

> **Honestidade técnica:** Capsicum rende mais quando o programa foi escrito
> para ele; para programas que não colaboram, a parede principal é a jail +
> usuário dedicado + MAC, e o Capsicum entra onde for aplicável sem quebrar o
> programa. Prometer "Capsicum em tudo" sem testar programa por programa seria
> propaganda, não engenharia (ver seção 10).


---

## 7. Permissões em detalhe: o modelo de decisão

Para a interface ser simples para quem só quer usar, cada pergunta do Guardião segue o
mesmo molde:

1. **Quem** está pedindo (nome e ícone do programa);
2. **O quê** exatamente (qual pasta, ler ou sincronizar, quais arquivos);
3. **Para onde** vai (destino na home oficial, quando for saída);
4. **Por quanto tempo** vale (só esta vez, enquanto o programa estiver aberto,
   ou como regra permanente daquele programa);
5. Botões claros: **Permitir** / **Negar** — e negar nunca quebra o programa de
   um jeito misterioso: ele simplesmente continua sem aquilo, como se a pasta
   não existisse.

Regras do modelo:

- **Negar é sempre seguro.** Nenhuma permissão negada pode travar o sistema,
  apagar arquivo ou deixar a caixa num estado estranho.
- **Permitir uma vez não vira permitir sempre.** Regra permanente é uma escolha
  separada, visível e revogável numa tela só de permissões por programa.
- **Pergunta demais também é defeito.** Se o Guardião perguntar a mesma coisa
  toda hora, você vai clicar "permitir" sem ler — e aí a parede vira teatro.
  Por isso as perguntas se concentram em dois momentos naturais: **ao abrir**
  (leitura liberada) e **ao fechar** (sincronização). Durante o uso, silêncio.
- **O programa não desenha a pergunta.** Quem pergunta é o Guardião, com a cara
  do sistema. Programa nenhum pode imitar a janela de permissão para te enganar
  (ver ameaças, seção 8).

---

## 8. Ameaças e defesas

O desenho parte do princípio de que **um dia um programa malicioso vai rodar
dentro de uma caixa**. Não é pessimismo: é o motivo de a caixa existir.

| Ameaça | Como tentaria | Defesa desenhada |
|---|---|---|
| **Espionar a home oficial** | Ler documentos, fotos, senhas salvas, histórico | A home oficial não existe no mundo da caixa (jail + usuário dedicado); a cópia da estrutura nasce filtrada pela lista de sensíveis, que nunca copia isso por padrão; leitura só da pasta liberada, via `nullfs` somente leitura |
| **Vazamento pela cópia da estrutura** | Configuração comum copiada carregando segredo embutido (token, senha, histórico disfarçado de preferência) | Lista de sensíveis segura de fábrica: na dúvida, não copia; arquivo que mistura preferência e segredo é sensível até prova em contrário; ajuste da lista é registrado e vale só para nascimentos seguintes |
| **Espionar outra caixa** | Alcançar arquivos/configurações de outro programa | Cada caixa é um dataset e uma jail separados; nenhuma caixa enxerga a existência das outras |
| **Alterar/apagar seus arquivos** | Escrever ou apagar na home oficial | Escrita só dentro da caixa; saída só pela sincronização aprovada, item a item |
| **Deixar armadilha para a sincronização** | Salvar executável/script disfarçado de documento, esperando você sincronizar e abrir | Sincronizado chega sem permissão de execução, com aviso quando tem cara de executável; você decide item a item |
| **Caminho traiçoeiro** | Link/atalho apontando para fora do destino, nome com `../` | O Guardião não segue link da caixa para fora; recusa ou neutraliza caminho que escape do destino aprovado |
| **Encher o disco** | Gravar sem parar até travar a máquina | Quota flexível do dataset por caixa, com aviso de crescimento (D46), + `rctl`; erro de "sem espaço" fica dentro do mundo dele |
| **Travar a máquina / os outros programas** | Consumir memória/CPU/processos sem limite | Limites `rctl` por caixa; encerrar o programa não afeta os demais |
| **Fingir ser o Guardião** | Desenhar janela falsa de permissão/sincronização para você clicar | A pergunta é desenhada pelo sistema, fora do alcance do programa; programa dentro da caixa não controla a interface do Guardião |
| **Sobreviver ao fechamento** | Deixar processo escondido rodando após fechar a janela | O Guardião só lacra/sincroniza/destrói após confirmar que **todos** os processos da jail terminaram |
| **Atacar a caixa vizinha pela rede/serviços** | Usar serviços locais para alcançar outro programa | Serviços locais não são ponte entre caixas por padrão; qualquer canal entre caixas é porta nova e exige decisão própria (seção 3.3) |
| **Você mesmo, sem querer** | Clicar "sincronizar tudo" sem olhar, substituir arquivo importante | Lista clara, substituição destacada, padrão nunca é substituir em silêncio, conflito pede escolha |
| **Programa honesto atacado de fora** | Outro programa mexendo nos arquivos/configuração dele | Isolamento nos dois sentidos: ninguém de fora (nem outra caixa, nem navegação comum) enxerga ou mexe dentro |

---

## 9. O que pode dar errado — e a resposta desenhada

| Problema | Resposta do circuito | O que você vê |
|---|---|---|
| Programa trava com trabalho não salvo na caixa | Encerramento forçado pelo Guardião, caixa lacrada, pergunta de sincronização normal | "O programa travou. O que estava salvo pode ser guardado. Quer ver?" |
| Queda de energia / sistema reinicia com caixas abertas | Caixas encontradas lacradas na inicialização; nenhuma destruída sozinha | Lista das caixas interrompidas para você decidir |
| Caixa enche o limite | Erro contido na caixa; Guardião avisa e oferece sincronizar/destruir ou ajustar limite | "Este programa encheu o espaço dele. O resto do sistema não foi afetado." |
| Disco cheio de verdade (home oficial sem espaço para sincronizar) | Sincronização pausa sem destruir a caixa; retoma quando houver espaço ou você escolher parte menor | "Não há espaço para guardar tudo. Nada foi apagado da caixa ainda." |
| Conflito de nome no destino | Pergunta por arquivo: substituir, manter os dois ou pular | Escolha clara, sem padrão destrutivo |
| Sincronização interrompida no meio (falha do Guardião/energia) | Registro permite retomar ou desfazer até estado consistente, relatando o que atravessou | "A cópia parou no meio. Estes arquivos já estão na sua home; estes ainda não." |
| Arquivo sincronizado estava corrompido na caixa | Conferência da cópia detecta diferença; item é marcado e não substitui o original bom sem aviso | "Este arquivo parece danificado. Manter o seu atual?" |
| Home permanente corrompida / programa não abre | Voltar a snapshot anterior guardado pelo Guardião, ou caixa nova + sincronizar o que der da antiga | Opções explicadas, com o que se perde em cada uma |
| Você apagou a permanente sem querer | Só apaga após decidir a sincronização; se houver retenção lacrada, recuperação pela porta oficial dentro do prazo | Confirmação que diz exatamente o que será perdido |
| Guardião não inicia | Nenhum programa abre "solto" como plano B; sistema avisa e oferece reparo/recuperação | "O Guardião não pôde iniciar, então nenhum programa foi aberto sem isolamento." |
| Relógio/estado do programa estranho após restaurar snapshot | Snapshot é do conteúdo da caixa, não promessa de estado interno do programa; interface avisa que o programa pode pedir para recomeçar algo | Aviso simples, sem jargão |

A regra por trás da tabela: **falha nunca vira perda silenciosa nem abertura de
atalho**. Quando algo dá errado, o circuito para num estado lacrado e te chama
para decidir — ele não decide sozinho nem destrói para "limpar o problema".

---

## 10. Limites honestos

O que este recurso **não** promete — dito antes, para ninguém descobrir depois:

1. **Não torna programa malicioso inofensivo dentro da caixa.** Ele pode
   bagunçar a própria caixa, apagar o que ele mesmo salvou lá e tentar te
   enganar na tela dele. O que ele não pode é alcançar fora sem a sua decisão.
2. **Não protege o que você aprova sincronizar.** Se você mandar sincronizar um
   arquivo ruim e depois abri-lo, a parede já fez a parte dela: mostrou a lista
   e esperou a sua decisão. Por isso a lista precisa ser clara de verdade.
3. **Não substitui cópia de segurança (backup) da home oficial.** Snapshot de
   caixa é recuperação do circuito, não backup dos seus documentos.
4. **Capsicum depende de colaboração** em muitos programas; onde não der para
   aplicar sem quebrar, a defesa é jail + usuário dedicado + MAC + limites.
   Cada programa pré-instalado precisa ser testado e o resultado registrado.
5. **Programa que exige acesso amplo ao sistema pode não funcionar isolado**
   (ferramentas de administração, por exemplo). A resposta honesta é dizer
   isso na lista de programas instalados, não furar a parede em silêncio.
6. **Canais laterais existem em qualquer sistema** (tempo de resposta, uso de
   recursos, tela/som compartilhados). O circuito fecha as portas de arquivo e
   de processo; não promete invisibilidade física absoluta.
7. **O Guardião é ponto crítico.** Se ele tiver um defeito grave, o circuito
   inteiro sofre. Mitigação: Guardião pequeno, sem funções supérfluas, com
   testes de segurança próprios e registro auditável das decisões.
8. **Revogar permissão com o programa aberto** pode, para algum mecanismo,
   só valer no próximo lançamento. Se for o caso, a tela diz isso na hora —
   nunca finge revogação instantânea que não aconteceu.
9. **A cópia da estrutura não é garantia de que todo programa funcione
   isolado.** Ela resolve o programa que estranha home vazia, mas programa que
   exige falar com outro programa, portas do sistema (rede, som, câmera) ou
   escrever fora da home continua podendo não funcionar — a resposta segue
   sendo a lista honesta e a decisão 5 da seção 11.4 (D46: permanente por tempo
   indefinido e, se nem assim, sem isolamento só com permissão expressa),
   nunca furar a parede em silêncio. E a lista de sensíveis é uma classificação: se um
   arquivo sensível estiver guardado num lugar de configuração comum, a
   fábrica pode não reconhecê-lo — por isso "na dúvida, não copia" e o ajuste
   da lista é seu.
10. **Desempenho:** criar dataset, copiar a estrutura, montar leitura e inventariar ao fechar custam
   tempo e disco. Precisa ser medido em máquina comum; se abrir programa ficar
   lento, o usuário desliga o recurso — e aí a segurança acabou. Simples e
   rápido também é requisito de segurança.
11. **Destruir é definitivo** (salvo retenção lacrada, se o criador aprovar
    essa opção). A interface precisa deixar isso impossível de não entender
    antes do clique.

---

## 11. Requisitos do recurso (RF, RNF e inversos)

IDs próprios deste recurso, prefixo **HI** (home isolada), para rastrear
requisito → critério de aceite → teste.

### 11.1. Requisitos funcionais (RF) — o que o recurso faz

| ID | Requisito |
|---|---|
| HI-RF-01 | Ao abrir qualquer programa, o sistema cria (ou reaproveita, se permanente) uma home isolada e lança o programa já dentro dela. |
| HI-RF-02 | A home isolada é **temporária por padrão** e destruída após o fechamento e a decisão de sincronização. |
| HI-RF-03 | O programa enxerga apenas a própria home isolada e as pastas de leitura que você liberou; não enxerga a home oficial, outras caixas nem o resto do sistema além do mínimo de funcionamento. |
| HI-RF-04 | Você pode liberar uma pasta da home oficial para um programa **como somente leitura**; o programa não altera, apaga nem cria nada nela. |
| HI-RF-05 | O programa escreve livremente dentro da própria caixa e em nenhum lugar fora dela. |
| HI-RF-06 | Ao fechar, o sistema pergunta se pode jogar os arquivos salvos na home oficial, mostrando lista e destinos, com opções **tudo, parte ou nada**. |
| HI-RF-07 | A sincronização copia somente o aprovado, confere a cópia e trata conflito de nome com a sua escolha (substituir, manter os dois ou pular). |
| HI-RF-08 | Você pode definir uma home como **permanente até decidir o contrário**, mantendo o mesmo isolamento; e pode reverter para temporária ou mandar destruir (após decidir a sincronização). |
| HI-RF-09 | No uso normal, você não enxerga nem mexe dentro da caixa; inspeção e recuperação acontecem só pela tela oficial do Guardião. |
| HI-RF-10 | Após travamento, queda de energia ou falha, as caixas interrompidas são apresentadas lacradas para você decidir sincronizar, manter ou destruir — nunca destruídas automaticamente. |
| HI-RF-11 | O sistema mostra, num lugar só, quais programas têm home permanente, quanto espaço cada uma ocupa e quais permissões permanentes existem, com revogação. |
| HI-RF-12 | O Guardião registra criação, permissões, sincronização (o que saiu e para onde), recuperação e destruição de cada caixa, em registro que o programa não alcança. |
| HI-RF-13 | A home isolada **nasce como cópia da estrutura da home principal** (pastas, configurações comuns, fontes, tema, idioma), filtrada pela lista de sensíveis: **documentos, fotos, senhas, chaves, histórico e arquivos pessoais nunca copiam por padrão**. A lista vem segura de fábrica (na dúvida, não copia), é **ajustável pelo usuário** com registro, e o ajuste vale para os nascimentos seguintes. A cópia é de verdade (não atalho nem espelho): escrita do programa fica na cópia até a sincronização aprovada. Home permanente recebe a cópia no nascimento e depois é reaproveitada como está. |

### 11.2. Requisitos não funcionais (RNF) — como o recurso se comporta

| ID | Requisito |
|---|---|
| HI-RNF-01 | **Base oficial do fork suave:** bootloader e kernel do fabricante, em fork suave; mecanismos oficiais primeiro e remendo só pela exceção D24. |
| HI-RNF-02 | **Simples para quem só quer usar:** abrir, usar e fechar programa sem terminal, sem jargão e sem perguntas durante o uso; perguntas só ao abrir (permissão) e ao fechar (sincronização). |
| HI-RNF-03 | **Desempenho em máquina comum:** abrir e fechar programa com caixa não pode ser perceptivelmente lento a ponto de incentivar desligar o recurso (medir e registrar os tempos). |
| HI-RNF-04 | **Contenção de recursos:** cada caixa tem quota de disco flexível com aviso de crescimento (D46) e limites de recursos; um programa não enche o disco nem trava os outros. |
| HI-RNF-05 | **Falha segura:** qualquer falha para num estado lacrado e chama você para decidir; nunca destrói, sincroniza ou abre atalho em silêncio. |
| HI-RNF-06 | **Guardião mínimo:** componente pequeno, privilégio estrito, sem função supérflua, com registro auditável. |
| HI-RNF-07 | **Linguagem simples:** toda pergunta e aviso em português claro, dizendo quem pede, o quê, para onde e por quanto tempo. |
| HI-RNF-08 | **Acessibilidade da decisão:** lista de sincronização legível por teclado e leitor de tela; nenhum item importante comunicado só por cor. |

### 11.3. Requisitos inversos (RI) — o que o recurso **não** deve fazer

| ID | Não deve |
|---|---|
| HI-RI-01 | Não dar a nenhum programa, por padrão ou por conveniência, acesso direto à home oficial. |
| HI-RI-02 | Não sincronizar, destruir ou tornar permanente nada sem decisão sua registrada. |
| HI-RI-03 | Não expor a caixa como pasta comum navegável no gerenciador de arquivos, nem criar atalho/modo que monte a caixa na home oficial. |
| HI-RI-04 | Não modificar bootloader nem kernel, nem usar mecanismo não oficial que quebre o suporte do fabricante. |
| HI-RI-05 | Não transformar arquivo vindo da caixa em executável na home oficial sem ação consciente sua posterior. |
| HI-RI-06 | Não seguir link/caminho da caixa que aponte para fora do destino de sincronização aprovado. |
| HI-RI-07 | Não abrir programa "solto" (sem isolamento) como plano B quando o Guardião falhar. |
| HI-RI-08 | Não prometer compatibilidade ou isolamento que não foi testado programa por programa. |
| HI-RI-09 | Não copiar item da lista de sensíveis para a caixa por padrão, nem transformar a cópia da estrutura em atalho/espelho vivo da home oficial. |

### 11.4. Cinco decisões fechadas pelo criador (D46/RF-84, 2027-01-01)

1. **Retenção pós-destruição: 30 dias de arrependimento.** Caixa temporária
   fechada sem sincronizar fica lacrada por 30 dias, reaberta só pelo
   Guardião para a pessoa escolher o que sincronizar; depois, destruição
   definitiva e espaço liberado.
2. **Privilégios por programa, como em celular.** Primeira vez que o programa
   usa um privilégio, o sistema pergunta em linguagem simples; básico
   (rede e som) liberado por padrão; sensível (microfone, câmera, área de
   transferência, pendrive, impressão) só com permissão na hora, dando e
   tirando privilégios depois, por programa e por conta. Identificação pelo
   uso real: a tentativa é barrada antes de passar, pois programa de fora
   nem sempre declara tudo antes.
3. **Limite de espaço flexível.** Sem teto fixo que quebre programa legítimo;
   a caixa cresce conforme precisa, o sistema avisa em linguagem simples se
   crescer demais e a pessoa aperta ou solta o limite por programa.
4. **Pontos de volta de 30 dias.** A home permanente guarda os pontos de
   volta dos últimos 30 dias; os antigos expiram sozinhos.
5. **Programa que não funciona isolado.** Primeiro ganha home isolada
   permanente, por tempo indefinido; se nem assim funcionar, aviso em
   linguagem simples de que será necessário usar sem isolamento, risco
   explicado e instalação assim só com permissão expressa, cancelar
   visível, registro e ponto de volta. Nunca furo silencioso.

**Cinco decisões da home isolada fechadas (D46/RF-84):** aprovado pelo criador em 2027-01-01, fechando as cinco decisões que estavam em aberto na home isolada. **1) Arrependimento de 30 dias:** ao fechar um programa sem guardar nada no cofre, a caixa temporária fica **lacrada por 30 dias** para arrependimento — reaberta só pelo Guardião, só para a pessoa escolher o que sincronizar — e depois é destruída de vez, liberando o espaço. **2) Privilégios por programa, como em celular:** na primeira vez que o programa usa um privilégio, o sistema pergunta em linguagem simples se aceita; o básico (rede e som) nasce liberado por padrão, e o sensível (microfone, câmera, área de transferência, pendrive e impressão) só passa com permissão da pessoa na hora, revogáveis, podendo dar e tirar privilégios depois, por programa e por conta. A identificação é **pelo uso real**: a tentativa é barrada antes de passar e o pedido aparece na primeira tentativa, pois programa de fora nem sempre declara tudo antes — nada passa em silêncio. **3) Limite de espaço flexível:** a caixa cresce conforme o programa precisa, sem teto fixo que quebre programa legítimo; se crescer demais, o sistema avisa em linguagem simples e a pessoa pode apertar ou soltar o limite por programa, sem apagar arquivo antigo por conta própria. **4) Pontos de volta de 30 dias:** a home permanente guarda pontos de volta dos **últimos 30 dias**; os mais antigos expiram sozinhos para não encher o disco, e voltar no tempo é só dentro daquela caixa, sem tocar no cofre nem no resto. **5) Programa que não funciona isolado:** primeiro ganha **home isolada permanente, por tempo indefinido** — mesma casa sempre, configurações e arquivos lá dentro, continuando sem enxergar o cofre nem o sistema; se nem assim funcionar, o sistema avisa em linguagem simples que será necessário usar **sem isolamento**, explica o risco e só instala assim com **permissão expressa** da pessoa, com **cancelar visível**, registro e ponto de volta — nunca em silêncio, nunca como plano B automático do Guardião. Detalhe: `docs/conceito/home-isolada.md` §11.4, circuitos 03/04, RF-84/RI-42/CU-26, ADR-024, risco R-25. Nada implementado ainda.

---

## 12. Critérios de aceite e testes futuros

Nada aqui foi implementado: esta seção é a **régua** para quando for. Cada
critério aponta para o requisito que ele prova; cada teste futuro aponta para o
critério. Sem teste verde, o recurso não está pronto — está só desenhado.

### 12.1. Critérios de aceite (CA)

| ID | Critério (observável, sem jargão) | Prova |
|---|---|---|
| HI-CA-01 | Abrir um programa qualquer: ele salva um arquivo e esse arquivo **não** aparece na home oficial nem em outra caixa; ao fechar, a pergunta de sincronização o oferece. | HI-RF-01, HI-RF-03, HI-RF-05, HI-RF-06 |
| HI-CA-02 | Responder "nada" na sincronização: a caixa temporária some, o espaço é liberado e nada dela resta navegável. | HI-RF-02, HI-RI-03 |
| HI-CA-03 | Responder "parte" marcando 1 de 3 arquivos: só o marcado chega à home oficial, conferido e no destino mostrado. | HI-RF-06, HI-RF-07 |
| HI-CA-04 | Liberar uma pasta como leitura: o programa abre os arquivos, tenta alterar/apagar e **não consegue**; o original fica intacto. | HI-RF-04 |
| HI-CA-05 | De dentro do programa, tentar alcançar a home oficial, outra caixa e arquivos do sistema: nenhum desses caminhos existe para ele. | HI-RF-03 |
| HI-CA-06 | No uso normal, procurar a caixa no gerenciador de arquivos: ela não aparece como pasta navegável. | HI-RF-09, HI-RI-03 |
| HI-CA-07 | Tornar permanente, fechar e reabrir: as coisas do programa estão lá, ainda isoladas; reverter para temporária destrói no próximo fechamento, após a pergunta. | HI-RF-08 |
| HI-CA-08 | Matar o programa à força / desligar a máquina com caixa aberta: na volta, a caixa é oferecida lacrada para decisão, nada destruído sozinho. | HI-RF-10, HI-RNF-05 |
| HI-CA-09 | Sincronizar arquivo com cara de executável e link apontando para fora: chega sem permissão de execução, com aviso; o link não é seguido para fora do destino. | HI-RI-05, HI-RI-06 |
| HI-CA-10 | Programa de teste que tenta encher o disco e travar a máquina: bate no limite da própria caixa, os outros programas seguem normais. | HI-RNF-04 |
| HI-CA-11 | Conferir a base: bootloader e kernel são os oficiais da versão adotada; qualquer divergência está inventariada/testada (D24). | HI-RNF-01, HI-RI-04 |
| HI-CA-12 | Derrubar o Guardião de propósito: nenhum programa abre sem isolamento; o sistema avisa em linguagem simples. | HI-RI-07, HI-RNF-05 |
| HI-CA-13 | Medir abrir/fechar programa com caixa em máquina comum e registrar os tempos; uso diário sem perguntas durante o trabalho. | HI-RNF-02, HI-RNF-03 |
| HI-CA-14 | Com documento, foto, senha/chave e histórico de teste na home principal e tema/idioma/fonte configurados: abrir programa em caixa nova e conferir de dentro que pastas, configurações comuns, fontes, tema e idioma estão lá — e que **nenhum** item sensível de teste está. Alterar a cópia de dentro não altera a home principal. Ajustar a lista de sensíveis e abrir caixa nova: o ajuste vale nela, sem mudar a caixa anterior. | HI-RF-13, HI-RI-09 |

### 12.2. Testes futuros (pirâmide + segurança)

| ID | Tipo | Teste | Critério |
|---|---|---|---|
| HI-T-01 | Unitário | Inventário da caixa lista corretamente o que nasceu/mudou em relação ao estado inicial | HI-CA-01, HI-CA-03 |
| HI-T-02 | Unitário | Regra de conflito de nome nunca escolhe substituir sozinha | HI-CA-03 |
| HI-T-03 | Unitário | Neutralização de link/caminho traiçoeiro recusa escapar do destino | HI-CA-09 |
| HI-T-04 | Integração | Criar → lançar isolado → salvar → fechar → sincronizar parte → destruir, de ponta a ponta | HI-CA-01 a HI-CA-03 |
| HI-T-05 | Integração | Leitura liberada via montagem somente leitura resiste a escrita/apagamento de dentro | HI-CA-04 |
| HI-T-06 | Integração | Permanente sobrevive a fechar/reabrir e a reiniciar a máquina, mantendo isolamento | HI-CA-07 |
| HI-T-07 | Integração | Queda simulada (matar processos, desligar a máquina virtual) gera recuperação lacrada, sem destruição automática | HI-CA-08 |
| HI-T-08 | Segurança | Programa de teste malicioso tenta: ler home oficial, ler outra caixa, escrever fora, deixar processo escondido, encher disco, imitar janela do Guardião — tudo deve falhar | HI-CA-05, HI-CA-10 |
| HI-T-09 | Segurança | Sincronização de executável disfarçado e de link para fora é neutralizada e avisada | HI-CA-09 |
| HI-T-10 | Segurança | Sem Guardião, nenhum lançamento acontece (sem plano B solto) | HI-CA-12 |
| HI-T-11 | E2E (uso real) | Pessoa comum, sem terminal: abrir editor, ler foto liberada, editar, fechar, sincronizar parte — só com as perguntas do Guardião | HI-CA-13 |
| HI-T-12 | E2E (uso real) | Fluxo permanente e fluxo de recuperação após queda, executados do jeito que o usuário vai usar (abrir, ver, decidir, conferir) | HI-CA-07, HI-CA-08 |
| HI-T-13 | Auditoria | Conferir hashes/versões de bootloader e kernel contra a base oficial e listar os mecanismos em uso | HI-CA-11 |
| HI-T-14 | Desempenho | Tempos de criar (incluindo a cópia da estrutura)/abrir/fechar/inventariar/destruir caixa em máquina comum, registrados por entrega | HI-CA-13 |
| HI-T-15 | Segurança | Home principal de teste povoada com itens sensíveis marcados (documento, foto, chave, histórico) e configurações comuns: caixa nova contém a estrutura e **zero** itens marcados; escrita na cópia não aparece na home principal; ajuste da lista só afeta nascimentos seguintes | HI-CA-14 |

---

## 13. Fontes oficiais

Somente fontes do fabricante (projeto FreeBSD), para justificar que cada
mecanismo da seção 6 é oficial e suportado — nada de blog, fórum ou "truque"
como base de arquitetura:

- **Containers / jails no Handbook** — o capítulo oficial sobre os mecanismos
  de contenção do FreeBSD, base da parede principal (jails):
  <https://docs.freebsd.org/en/books/handbook/containers/>
- **FreeBSD Handbook (livro completo)** — a referência oficial geral do sistema,
  incluindo administração, segurança e os demais mecanismos citados:
  <https://docs.freebsd.org/en/books/handbook/book/>
- **`mac(4)` — Mandatory Access Control** — página de manual oficial do
  arcabouço MAC, a camada de política obrigatória:
  <https://man.freebsd.org/cgi/man.cgi?query=mac&sektion=4&format=html>
- **`mount_nullfs(8)`** — página de manual oficial da montagem `nullfs`, usada
  para a pasta de leitura liberada entrar na caixa como somente leitura:
  <https://man.freebsd.org/cgi/man.cgi?query=mount_nullfs&sektion=8&apropos=0&manpath=FreeBSD+14.3-RELEASE+and+Ports>
- **`zfs(8)`** — página de manual oficial do ZFS, base dos datasets por caixa,
  quotas e snapshots de recuperação:
  <https://man.freebsd.org/cgi/man.cgi?query=zfs&sektion=8&format=html>

> Antes da implementação (etapa de pesquisa/projeto físico), conferir cada
> mecanismo — incluindo Capsicum, usuários dedicados e `rctl` — na documentação
> oficial **da versão exata do FreeBSD adotada** e registrar versão e trechos
> usados. Se algum mecanismo não estiver disponível ou se comportar diferente
> naquela versão, o desenho se ajusta à fonte oficial, nunca o contrário.

---

## 14. Resumo para guardar

- Cada programa ganha uma **casa temporária lacrada**, que nasce como **cópia
  da estrutura da sua home principal sem o sensível** (lista segura de
  fábrica, ajustável por você); permanente só se você mandar, e mesmo assim
  lacrada.
- **Dentro não enxerga fora; fora não enxerga dentro** no uso normal. Nada
  ataca ela e ela não ataca nada.
- A **única porta é o Guardião**, e quem assina a saída é **você**: ao fechar,
  sincronizar **tudo, parte ou nada** — antes de qualquer destruição.
- Recuperação e emergência usam **a mesma porta oficial**; falha para lacrada
  e te chama, nunca destrói nem abre atalho em silêncio.
- Tudo com **mecanismos oficiais do FreeBSD** (jails, Capsicum, MAC, ZFS,
  `nullfs` somente leitura, usuários dedicados, `rctl`), **sem mexer em
  bootloader nem kernel**, mantendo o suporte do fabricante.

**Nada entra nem sai sem passar pelo Guardião e pela sua decisão.**

## Diagrama de sequência — sincronizar escolhendo

```mermaid
sequenceDiagram
    actor U as Pessoa
    participant G as Guardião
    participant C as Caixa do programa
    participant H as Home oficial (cofre)
    C-->>G: arquivos produzidos na caixa
    G-->>U: lista para marcar o que guardar
    U->>G: aprova tudo, parte ou nada
    G->>H: copia só o aprovado, com histórico
    G->>C: destrói o resto da caixa temporária
```

## Pontos de volta pontuais, só em mudanças reais (D47/RF-85)

**Pontos de volta pontuais, só em mudanças reais (D47/RF-85):** aprovado pelo criador em 2027-01-01. Ponto de volta **não nasce por calendário nem por ligar o computador**: ele é criado **pontualmente, só antes de mudança real** no sistema ou na home — atualização da base/programas/Debian, instalação, desinstalação ou atualização de programa, mudança importante de configuração, sincronização relevante para o cofre, instalação sem isolamento e porta do especialista. Ligar, desligar, entrar na conta, abrir/fechar programa sem mudança relevante e passar o dia **não criam ponto novo**, para economizar espaço. Se nada mudou desde o último ponto, nenhum ponto duplicado é criado. A **retenção continua de 30 dias** (D46): pontos de mudanças reais dos últimos 30 dias ficam guardados e os mais antigos expiram sozinhos, liberando o espaço; voltar no tempo é só dentro do sistema/home afetado, sem tocar no cofre. Detalhe: circuitos 03/05, fluxograma completo, RF-85/RI-43/CU-27, ADR-025, risco R-26. Nada implementado ainda.

```mermaid
flowchart TD
    A[Ligou o computador / entrou na conta] --> B{Houve mudança real?}
    B -->|não: só ligou, abriu ou fechou| C[Nenhum ponto novo<br/>espaço economizado]
    B -->|sim: atualização, instalação,<br/>configuração, sincronização relevante| D[Cria ponto de volta<br/>antes da mudança]
    D --> E[Mudança acontece e é provada]
    E --> F[Ponto guardado por 30 dias]
    F --> G[Mais de 30 dias: expira sozinho<br/>e libera o espaço]
```

Em uma frase: ponto de volta só em mudança real, nunca por ligar o computador, guardado por 30 dias.
