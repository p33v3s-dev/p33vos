# Como testar o MVP

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../../src/m1-configuracao/README.md) · [M2 — Instalador](../../../src/m2-instalador/README.md) · [M3 — Programas](../../../src/m3-programas/README.md) · [M4 — Atualizador](../../../src/m4-atualizador/README.md) · [M5 — Guardião](../../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../../circuitos/README.md).

> [!TIP]
> **Em uma frase:** o passo a passo para testar o MVP com segurança, sem apagar nada do seu computador.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

1. Confira o SHA256 da ISO com o arquivo `.sha256` ao lado dela.
2. Crie uma VM UEFI (VirtualBox: Ativar EFI; VMware: Firmware UEFI;
   QEMU: OVMF), Secure Boot desligado, 4 GB de RAM ou mais.
3. Anexe `p33vos-mvp-liga-e-entra.iso` como CD e ligue. (A ISO
   histórica de 2026-12-28 foi gerada com o codinome anterior no nome
   do arquivo; builds novos usam o nome acima.)
4. Esperado: boot da base oficial com a camada P33VOS, sem tocar em
   kernel/bootloader. Esc no boot mostra detalhes do loader oficial.

```mermaid
flowchart LR
    N0["Conferir SHA256"] --> N1["VM UEFI sem Secure Boot"]
    N1 --> N2["Anexar ISO e ligar"]
    N2 --> N3["Boot com camada P33VOS"]
```

Este MVP histórico ainda não prova o bootloader amigável D25; a captura mostra o instalador oficial.
