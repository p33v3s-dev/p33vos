# MVP "liga e entra" — entrega 1

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../../src/m1-configuracao/README.md) · [M2 — Instalador](../../../src/m2-instalador/README.md) · [M3 — Programas](../../../src/m3-programas/README.md) · [M4 — Atualizador](../../../src/m4-atualizador/README.md) · [M5 — Guardião](../../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o primeiro teste real: ligou e entrou na tela de boas-vindas, sem prometer o que ainda não existe.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

![Tela de boas-vindas do MVP](tela-boot-mvp.png)

Base FreeBSD 15.2-RELEASE oficial sem alteração neste MVP histórico (kernel/bootloader originais,
hash conferido no build) + camada mínima M1 (configuração) e perfil M6.
A ISO é gerada por `scripts/gerar-iso-mvp.sh`, fica em `build/` fora do
repositório e só vira asset de release depois do teste e do "pode" do criador.

Limites honestos desta entrega: é a primeira ISO testável do circuito
liga → entra; instalador gráfico final, programas de fábrica, atualizador, Guardião e
Linux configurado são as entregas seguintes da etapa 7. KDE completo vem
dos pacotes oficiais na evolução do MVP; não prometer o que a captura real
ainda não prova.

## Prova desta entrega (2026-12-28)

- ISO gerada: `p4uos-mvp-liga-e-entra.iso`, 1,4 GB, SHA256
  `1ff8ea97ed812e8067dbcb9a635cc3705f5366ae6beb2c8df15d20c863314199`
  (artefato local em `build/`, fora do repositório; release só após o
  teste do criador e o "pode"). O nome acima é o do artefato histórico
  de 2026-12-28, preservado com seu SHA256; builds novos do script geram
  `p33vos-mvp-liga-e-entra.iso`.
- Base oficial conferida: SHA256 da ISO oficial e do `.xz` iguais aos
  publicados pelo projeto FreeBSD; kernel/bootloader com hash idêntico
  antes/depois da camada (prova no build).
- Boot real em QEMU+OVMF (UEFI, 4 GB): chegou à tela de boas-vindas do
  instalador oficial — captura em `tela-boot-mvp.png`.
- Ainda não prova: desktop KDE, login gráfico e boot silencioso com logo
  próprio. Isso é a evolução imediata do MVP, sem esconder o estado atual.
- Premissas de 2026-12-29 (D23) valem para a evolução, não para este MVP já
  gerado: instalar/atualizar a base por **pkgbase** como caminho principal
  e desktop em **sessão Wayland** (SDDM sob KWin Wayland; X11 antigo via Xwayland; Wine em Wayland direto por padrão,
  Xwayland automático se exigir, testados). Nada disso foi provado nesta ISO ainda.

```mermaid
flowchart LR
    N0["Base oficial conferida"] --> N1["Camada mínima"]
    N1 --> N2["ISO local"]
    N2 --> N3["Boot provado em QEMU"]
    N3 --> N4["Teste e pode do criador"]
```
