# Rastreabilidade completa

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** cada decisão aponta para requisito, circuito, módulo e prova — sem órfão.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Cada decisão do criador precisa ser encontrável em requisito, circuito, módulo e prova — sem órfão e sem promessa solta. Esta tabela é o índice; o detalhe vive nos documentos ligados.

| Decisão | Requisitos | Circuito | Módulos | Prova |
|---|---|---|---|---|
| Base oficial, suporte do fabricante | RN-01…RN-03, RI-01, RI-02 | 00, 07 | M1 — Configuração | Inventário da fronteira, troca de base em VM |
| Fork suave (sistema derivado) com suporte oficial (D24/D27) | RN-12, RF-69, RF-70, RNF-20, RI-28 | 05, 07 | M1 — Configuração · M4 — Atualizador | Degrau por mudança; base nova + peças com teste automático verde; remendo com ciclo de vida |
| Simples para quem só quer usar, dois cliques | RF-01…RF-13, RNF-01, RNF-02 | 01, 02 | M2 — Instalador · M6 — Perfil KDE | Roteiro leigo sem terminal |
| Home isolada, cópia sem o sensível | RF-29…RF-35, RF-47, RI-08, RI-18 | 03, 04 | M5 — Guardião | Leitura cruzada negada, sincronização aprovada |
| Atualização com volta atrás | RF-36…RF-38, RNF-07 | 05 | M4 — Atualizador · M3 — Programas | Atualização quebrada simulada |
| Premissas oficiais: pkgbase principal + sessão Wayland (D23) | RN-11, RF-67, RF-68, RNF-19, RI-27 | 01, 02, 05, 08 | M2 — Instalador · M4 — Atualizador · M6 — Perfil KDE · M8 — Compatibilidade isolada | Instalar/atualizar por pkgbase com ponto de volta ZFS; sessão Wayland conferida; Wayland direto/Xwayland automático na lista honesta; conferidor sem premissa velha |
| Wine em Wayland direto por padrão; Xwayland automático (D34) | RF-76, RI-34, CU-18 | 08 | M8 — Compatibilidade isolada · M6 — Perfil KDE | Primeira abertura direta, detecção/troca automática, escolha no contêiner, reteste após atualizar o Wine, tela/GPU/captura na lista honesta |
| Linux invisível, leve e leigo | RF-48…RF-52, RF-58, RNF-15, RNF-16 | 06 | M7 — Linux invisível | Dois cliques `.deb`, medições |
| Compatibilidade isolada | RF-53…RF-57, RI-23 | 08 | M8 — Compatibilidade isolada | Dois cliques `.exe`/`.msi`, lista honesta |
| Contas: usuário comum primeiro | RF-59…RF-63, RNF-17, RI-25 | 09 | M1 — Configuração · M6 — Perfil KDE | Elevação curta, `root` recusado |
| Diagramas e referência M1–M8 em tudo | RF-64, RF-65 | Todos | Todos | Conferidor automático |
| Governança e qualidade de grande empresa | RF-66, RNF-18, RI-26 | Todos | Todos | Esta pasta + portões de qualidade |

```mermaid
flowchart LR
    D["Decisão do criador"] --> R["Requisito com ID"]
    R --> C["Circuito desenhado"]
    C --> M["Módulo dono"]
    M --> T["Teste e evidência"]
    T -->|"falhou"| D
```

D25/RF-71/RI-29/ADR-013/R-14 rastreiam o bootloader amigável do requisito à arte, circuito 01, teste de boot e risco.

D26/RF-72/RI-30/ADR-014/R-15 rastreiam o ciclo de vida da base Linux do requisito ao circuito 06, teste e risco.

D30/RF-74/RNF-21/RI-32/CU-17/ADR-015/R-16 rastreiam a defesa em camadas contra vírus do requisito aos circuitos 03/05/06/08/09, módulos M1/M4/M5/M7/M8 e prova de contenção/remoção/volta ao ponto limpo. Limite: impossível absoluto não existe; isolamento não é antivírus.

D38/RF-77/RI-35/CU-19/ADR-017/R-18 rastreiam a porta do especialista do requisito ao circuito 09, módulos M1/M4/M5/M6 e prova de casca sem escrita pelo caminho comum, cancelar sem efeito e programa incapaz de disparar a porta.

D39/RF-78/RNF-22/RI-36/CU-20/ADR-018/R-19 rastreiam o ZFS resiliente do requisito aos circuitos 00/01/02/05/07/09, módulos M1/M2/M4/M5 e provas de desligamento brusco repetido, corrupção detectada, volta ao ponto limpo e desempenho medido/publicado.

D40/RF-79/RNF-23/RI-37/CU-21/ADR-019/R-20 rastreiam o ambiente gráfico único e original do requisito à etapa 4 §9, circuito 01, módulo M6 e provas de conceito aprovado tela por tela, captura real, acessibilidade e desempenho medido.

D42/RF-80/RI-38/CU-22/ADR-020/R-21 rastreiam atualização automática total sem senha e Debian já na instalação da decisão aos circuitos 02/05/06, fluxograma, módulos M2/M3/M4/M7 e provas dos três ciclos, falha com volta sozinha e primeiro `.deb` sem baixar a base.

D43/RF-81/RI-39/CU-23/ADR-021/R-22 rastreiam o ícone discreto de atualização da decisão aos circuitos 01/05, fluxograma, módulos M4/M6 e prova de foco intacto, aviso de poucos segundos e ícone só durante a atualização.

D44/RF-82/RI-40/CU-24/ADR-022/R-23 rastreiam o ícone discreto também na atualização da VM Debian da decisão aos circuitos 05/06, fluxograma, módulos M4/M6/M7 e prova de detecção/acompanhamento por trás, um só sinal, foco intacto e ícone só durante a atualização.

D45/RF-83/RNF-24/RI-41/CU-25/ADR-023/R-24 rastreiam o Debian enxuto na instalação da decisão aos circuitos 02/05/06, fluxograma, módulos M2/M4/M7 e provas de tamanho medido da mídia/base/disco, primeiro `.deb` sem baixar a base, dependência compartilhada uma vez só, desinstalar devolvendo espaço e limites offline/programa pesado declarados.

D46/RF-84/RI-42/CU-26/ADR-024/R-25 rastreiam as cinco decisões da home isolada da decisão aos circuitos 03/04, fluxograma, módulos M5/M6/M7/M8 e provas de arrependimento de 30 dias, privilégio sensível perguntado antes de passar e revogável, limite flexível com aviso, pontos de volta de 30 dias, permanente por tempo indefinido e sem isolamento só com permissão expressa.

D47/RF-85/RI-43/CU-27/ADR-025/R-26 rastreiam os pontos de volta pontuais da decisão aos circuitos 03/05, fluxograma, módulos M4/M5 e provas de boot sem mudança sem ponto novo, mudança real com ponto antes e expiração de 30 dias liberando espaço.
