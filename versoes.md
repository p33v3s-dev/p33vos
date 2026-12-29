# Versões fixadas

> **Referência dos módulos (M1–M8):** [M1 — Configuração](src/m1-configuracao/README.md) · [M2 — Instalador](src/m2-instalador/README.md) · [M3 — Programas](src/m3-programas/README.md) · [M4 — Atualizador](src/m4-atualizador/README.md) · [M5 — Guardião](src/m5-guardiao/README.md) · [M6 — Perfil KDE](src/m6-perfil-kde/README.md) · [M7 — Linux invisível](src/m7-linux/README.md) · [M8 — Compatibilidade isolada](src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](docs/circuitos/README.md).

> [!TIP]
> **Em uma frase:** aqui ficam as versões exatas da base e das peças, com fonte oficial, para atualizar sem adivinhar.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

| Peça | Versão | Fonte oficial | Conferência |
|---|---|---|---|
| Base | FreeBSD 15.2-RELEASE amd64 — suporte até **30/09/2027**; série 15 até **31/12/2029** | https://lists.freebsd.org/archives/freebsd-announce/2026-December/000375.html | SHA256 oficial da ISO conferido no build |
| Instalação/atualização da base | **pkgbase** (sistema base empacotado) — método recomendado do fabricante na 15.2; `freebsd-update` só transição (D23/RF-67) | https://lists.freebsd.org/archives/freebsd-announce/2026-December/000375.html | M2/M4 nascem com pkgbase principal + ponto de volta ZFS; prova na entrega correspondente |
| Desktop (M6) | KDE Plasma **6.8.4**, sessão **Wayland** exclusiva (6.7 foi o último com X11); login SDDM sob KWin Wayland; X11 antigo via Xwayland; Wine em Wayland direto por padrão, Xwayland automático se exigir (D23/D34, RF-68/RF-76) | https://www.freebsd.org/status/report-2026-07-2026-09/kde/ · https://cgit.freebsd.org/ports/commit/?id=a9ddf21755d34dcf9b4f63567baf4e010a68ee48 | Versão conferida na árvore de ports em 01/12/2026; sessão e Wayland direto/Xwayland automático provados na entrega do M6/M8 |
| ISO base (disc1) | FreeBSD-15.2-RELEASE-amd64-disc1.iso | https://download.freebsd.org/ftp/releases/amd64/amd64/ISO-IMAGES/15.2/ | `ca434b4ab155ac8d68938ef19bcbbda18041dd7b67e3c9ce2ffa5ac2d5185b7a` |

| Wine (M8) | a fixar na entrega 5.1 | fonte oficial do Wine/FreeBSD ports | lista honesta provada nessa versão |
| Base Debian (M7) | ISO/base correta a fixar na entrega 5; vigiar nova versão/correção crítica/fim de suporte (D26/RF-72) | origens oficiais Debian, assinatura/hash verificados | lista honesta + reconstrução/migração/volta atrás provadas; nunca VM velha vulnerável esquecida |

Kernel e bootloader são os oficiais dessa base; cara do bootloader é nossa
sobre o oficial (D25), em fork suave e com remendo só pela exceção D24. Nunca
distribuir sistema proprietário de terceiro nem material do fabricante dele: VM de sistema proprietário de terceiro só com licença do usuário. Atualizar a
base é mudança registrada aqui e no CHANGELOG, testada, com volta atrás —
incluindo reconferir método recomendado (pkgbase), sessão gráfica (Wayland)
e datas de suporte nas fontes oficiais (RNF-19). Conferência de premissas
registrada em 2026-12-29 (D23); nada implementado ainda.

```mermaid
flowchart LR
    N0["Fonte oficial"] --> N1["Versão fixada com hash<br/>pkgbase · Wayland · suporte"]
    N1 --> N2["Teste na entrega"]
    N2 --> N3["Atualizar registrado com volta atrás"]
```
