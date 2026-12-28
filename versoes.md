# Versões fixadas

> **Referência dos módulos (M1–M8):** [M1 — Configuração](src/m1-configuracao/README.md) · [M2 — Instalador](src/m2-instalador/README.md) · [M3 — Loja](src/m3-loja/README.md) · [M4 — Atualizador](src/m4-atualizador/README.md) · [M5 — Guardião](src/m5-guardiao/README.md) · [M6 — Perfil KDE](src/m6-perfil-kde/README.md) · [M7 — Linux invisível](src/m7-linux/README.md) · [M8 — Wine invisível](src/m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](docs/circuitos/README.md).

| Peça | Versão | Fonte oficial | Conferência |
|---|---|---|---|
| Base | FreeBSD 15.2-RELEASE amd64 | https://lists.freebsd.org/archives/freebsd-announce/2026-December/000375.html | SHA256 oficial da ISO conferido no build |
| ISO base (disc1) | FreeBSD-15.2-RELEASE-amd64-disc1.iso | https://download.freebsd.org/ftp/releases/amd64/amd64/ISO-IMAGES/15.2/ | `ca434b4ab155ac8d68938ef19bcbbda18041dd7b67e3c9ce2ffa5ac2d5185b7a` |

| Wine (M8) | a fixar na entrega 5.1 | fonte oficial do Wine/FreeBSD ports | lista honesta provada nessa versão |
| Bases Debian/Rocky (M7) | a fixar na entrega 5 | fontes oficiais Debian/Rocky | lista honesta provada nessas versões |

Kernel e bootloader são os oficiais dessa base, sem alteração. Nunca
distribuir Windows/Microsoft: VM Windows só com licença do usuário. Atualizar a
base é mudança registrada aqui e no CHANGELOG, testada, com volta atrás.

```mermaid
flowchart LR
    N0["Fonte oficial"] --> N1["Versão fixada com hash"]
    N1 --> N2["Teste na entrega"]
    N2 --> N3["Atualizar registrado com volta atrás"]
```
