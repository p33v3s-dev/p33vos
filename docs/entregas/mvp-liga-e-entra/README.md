# MVP "liga e entra" — entrega 1

Base FreeBSD 15.2-RELEASE oficial intocada (kernel/bootloader originais,
hash conferido no build) + camada mínima M1 (configuração) e perfil M6.
A ISO é gerada por `scripts/gerar-iso-mvp.sh`, fica em `build/` fora do
repositório e só vira asset de release depois do teste e do "pode" do criador.

Limites honestos desta entrega: é a primeira ISO testável do circuito
liga → entra; instalador gráfico final, loja, atualizador, Guardião e
Linux configurado são as entregas seguintes da etapa 7. KDE completo vem
dos pacotes oficiais na evolução do MVP; não prometer o que a captura real
ainda não prova.

## Prova desta entrega (2026-12-28)

- ISO gerada: `p4uos-mvp-liga-e-entra.iso`, 1,4 GB, SHA256
  `1ff8ea97ed812e8067dbcb9a635cc3705f5366ae6beb2c8df15d20c863314199`
  (artefato local em `build/`, fora do repositório; release só após o
  teste do criador e o "pode").
- Base oficial conferida: SHA256 da ISO oficial e do `.xz` iguais aos
  publicados pelo projeto FreeBSD; kernel/bootloader com hash idêntico
  antes/depois da camada (prova no build).
- Boot real em QEMU+OVMF (UEFI, 4 GB): chegou à tela de boas-vindas do
  instalador oficial — captura em `tela-boot-mvp.png`.
- Ainda não prova: desktop KDE, login gráfico e boot silencioso com logo
  próprio. Isso é a evolução imediata do MVP, sem esconder o estado atual.

```mermaid
flowchart LR
    N0["Base oficial conferida"] --> N1["Camada mínima"]
    N1 --> N2["ISO local"]
    N2 --> N3["Boot provado em QEMU"]
    N3 --> N4["Teste e pode do criador"]
```
