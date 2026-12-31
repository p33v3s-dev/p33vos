# Registro de riscos

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o que pode dar errado, quem é dono de cada risco e qual é a resposta decidida.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Risco registrado não é medo: é plano. Cada risco tem dono (módulo), sinal de alerta e resposta decidida antes de acontecer. Revisado a cada entrega e a cada troca de base oficial.

| # | Risco | Impacto | Resposta decidida | Dono |
|---|---|---|---|---|
| R-01 | Base oficial nova quebra a camada | Alto | Ponto de volta antes de atualizar; reaplicar camada em VM e só publicar verde; rollback em poucos cliques | M4 — Atualizador |
| R-02 | Hardware sem driver oficial | Alto | Lista honesta, aviso antes de instalar, nunca promessa universal | M2 — Instalador |
| R-03 | Pacote Linux ou .exe/.msi não roda isolado | Médio | Lista honesta, mensagem simples antes, contêiner removível sem resto | M7 — Linux invisível · M8 — Compatibilidade isolada |
| R-04 | Programa malicioso tenta sair da caixa | Alto | Home isolada nos dois sentidos, sem admin, sincronização só aprovada | M5 — Guardião |
| R-05 | Cópia da estrutura vaza o sensível | Alto | Lista segura de fábrica, “na dúvida, não copia”, teste dedicado | M5 — Guardião |
| R-06 | Atualização quebra e pessoa fica sem sistema | Alto | Ponto de volta ZFS/ambiente de boot anterior preservado, atualização pelo pkgbase e volta atrás provada em VM | M4 — Atualizador |
| R-11 | Programa X11 antigo estranha o Xwayland ou programa .exe/.msi estranha Wayland direto/exige a ponte (tela, GPU, captura) | Médio | Wine em Wayland direto por padrão, detecção automática na primeira abertura, escolha guardada no contêiner, reteste após atualizar o Wine e teste próprio na lista honesta do M8 antes de anunciar; limite dito antes; nunca prometer sessão X11 (D23/D34, RF-68/RF-76) | M6 — Perfil KDE · M8 — Compatibilidade isolada |
| R-12 | Base fixada sai de suporte ou premissa oficial muda (método/sessão) | Alto | Reconferir fontes oficiais a cada troca de base (RNF-19); 15.2 até 30/09/2027, série 15 até 31/12/2029; trocar a base pelo pkgbase com ponto de volta | M2 — Instalador · M4 — Atualizador |
| R-07 | Disco enche com bases/contêineres | Médio | Base mínima sob demanda, limpeza automática, desinstalar devolve espaço, medição por release | M7 — Linux invisível |
| R-08 | Nome/marca de terceiro em arte ou texto | Médio | Arte própria, revisão visual e de nomes antes de publicar | M6 — Perfil KDE |
| R-09 | Documentação desatualiza e agente replica errado | Médio | Conferidor automático, varredura a cada decisão, AGENTS como fonte de replicação | Todos |
| R-15 | VM/base Linux velha vulnerável esquecida ou imagem de origem duvidosa | Alto | Origem oficial verificada, inventário de versão/suporte, monitoramento de correção crítica, reconstrução com ponto de volta/migração/teste e bloqueio/aviso (D26/RF-72) | M7 — Linux invisível · M4 — Atualizador |
| R-16 | Usuário leigo instala vírus/programa malicioso | Alto | Defesa em camadas D30: nasce isolado sem home oficial/admin/sistema, base lacrada, desinstalar remove contêiner e vírus junto, elevação só no momento certo, ponto de volta limpo e atualização oficial rápida; nunca prometer impossível absoluto/antivírus (RF-74/RI-32) | M5 — Guardião · M1 — Configuração · M4 — Atualizador |
| R-17 | Detecção Wayland/Xwayland escolhe caminho errado ou escolha velha sobrevive à atualização do Wine | Médio | Wayland direto por padrão; detecção na primeira abertura; escolha guardada no contêiner; reteste após atualizar o Wine; lista honesta com caminho e tela/GPU/captura; pessoa nunca vê a escolha (D34/RF-76) | M8 — Compatibilidade isolada · M6 — Perfil KDE |
| R-18 | Porta do especialista virar brecha automática/escondida ou usuário comum instalar na casca | Alto | Base é casca lacrada; caminho comum sem escrita na base; porta técnica deliberada com ação humana consciente, mensagem clara com risco e cancelar visível, confirmação expressa, registro e ponto de volta; programa/vírus não dispara sozinho (D38/RF-77) | M1 — Configuração · M6 — Perfil KDE |
| R-14 | Boot bonito esconde recuperação ou promete apagar firmware | Alto | Esc/menu simples/voltar versão sempre alcançáveis, firmware declarado, boot gravado e teste a cada base (D25/RF-71) | M1 — Configuração · M6 — Perfil KDE |
| R-13 | Remendos crescem e viram fork divergente/suporte eterno, ou peça nossa segura correção oficial | Alto | Degraus de D24, inventário com dono/revisão/plano de saída, teste automático a cada base, publicar só verde e contribuição ao fabricante; crescimento bloqueia release | M1 — Configuração · M4 — Atualizador |
| R-10 | Pessoa leiga trava numa tela | Alto | Zero jargão, roteiro leigo testado, erro em linguagem simples dizendo o que fazer | M6 — Perfil KDE |

```mermaid
flowchart LR
    I["Identificar risco"] --> A["Avaliar impacto"]
    A --> P["Plano e dono"]
    P --> T["Teste que prova a resposta"]
    T -->|"falhou"| P
    T -->|"passou"| M["Monitorar a cada release"]
    M --> I
```

**R-19 — Corrupção, desligamento brusco ou proteção custando desempenho:** resposta decidida é ZFS ativo por padrão com integridade conferida, último estado íntegro, pontos de volta, compressão leve, cache inteligente, verificação em hora ociosa e desempenho medido/publicado por entrega (D39/RF-78/RNF-22). Donos: M1 — Configuração · M2 — Instalador · M4 — Atualizador. Limite: snapshot não é backup e falha física pode exigir cópia externa.

**R-20 — Visual copiado, feio ou declarado pronto sem prova:** resposta decidida é identidade original do zero sobre o KDE oficial, conceito aprovado pelo criador tela por tela, captura real comparada ao conceito antes de publicar, acessibilidade e desempenho medidos (D40/RF-79/RNF-23). Dono: M6 — Perfil KDE. Limite: originalidade reduz risco de marca, sem garantia jurídica absoluta; nome oficial elegante em aberto com checagem formal de marca (D41).

**R-21 — Atualização automática sem senha virar poder aberto ou quebrar em silêncio (D42/RF-80):** **Atualização automática total e Debian já na instalação (D42/RF-80):** tudo atualiza **sozinho, sem senha, sem forçar e sem a pessoa precisar ver ou clicar** — **base FreeBSD oficial**, **programas oficiais instalados** e **VM Debian** — em **ciclos separados**, só de origem oficial verificada, com **ponto de volta** antes, teste e **falha voltando sozinha** com aviso simples depois. Quem executa é serviço do sistema com poder estreito e registrado, nunca programa de fora nem elevação aberta; reinício nunca é forçado no meio do trabalho — quando a troca exigir boot, ela é preparada e confirmada na próxima entrada natural. A **VM/base Debian mínima verificada já vem junto na mídia/instalação, pronta de fábrica**, para o primeiro `.deb` não esperar baixar; ISO/disco maiores são o limite honesto, medido por entrega. Se a Debian instalada estiver atrás de correção crítica, ela atualiza automaticamente em segundo plano e uso novo inseguro é barrado com frase simples até ficar segura. Dono: M4 — Atualizador, com M7 — Linux invisível no ciclo Debian.

**R-22 — Atualização invisível demais ou aviso que atrapalha (D43/RF-81):** **Ícone discreto de atualização (D43/RF-81):** durante a atualização automática (D42), aparece **um único ícone ao lado do relógio** na barra, para a pessoa saber que eventual lentidão de rede ou desempenho vem da atualização — sem precisar abrir nada nem fazer nada. Ao começar, um **aviso rápido de poucos segundos** surge na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco**, sem botão obrigatório e sem interromper o trabalho; ele some sozinho. O ícone fica só enquanto atualiza e **desaparece ao terminar**; clicar nele é opcional e mostra só frase simples do estado, nunca palavra técnica, senha ou pedido de ação. Falha continua avisada depois, em frase simples, sem travar o uso (D42). Nada de janela no meio da tela, som ou insistência: ciência discreta, trabalho intacto. Dono: M6 — Perfil KDE, com M4 — Atualizador sinalizando estado.

**R-23 — Atualização Debian invisível demais ou sinal técnico que confunde (D44/RF-82):** **Ícone discreto também na atualização da VM Debian (D44/RF-82):** o sistema sabe, por trás, quando a **VM Debian** precisa atualizar — nova versão, correção comum ou crítica e fim de suporte — e **acompanha o andamento** da atualização automática dela (D42) sem a pessoa precisar ver, clicar ou pôr senha. Para a pessoa, é **o mesmo sinal único** de qualquer atualização: **um único ícone ao lado do relógio** enquanto atualiza e **aviso rápido de poucos segundos** na **parte inferior da tela, bem escondido**, em frase simples (“Atualizando o sistema…”), **sem roubar o foco** nem interromper o trabalho; o ícone **desaparece ao terminar**. Nunca ícone separado, palavra técnica, nome de máquina virtual, senha ou pedido de ação: a pessoa só sabe que eventual lentidão de rede ou desempenho vem de uma atualização. Falha ou reconstrução volta atrás sozinha e avisa depois em frase simples, sem travar o uso. Donos: M7 — Linux invisível detectando/acompanhando, M4 — Atualizador coordenando e M6 — Perfil KDE mostrando o mesmo sinal único.
