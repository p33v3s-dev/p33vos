# Suporte e manutenção

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Loja](../../src/m3-loja/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Wine invisível](../../src/m8-windows/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

Quem cuida do quê, para o suporte nunca cair no colo errado: base oficial é do fabricante (FreeBSD), nossa camada é nossa, programa de fora é de quem fez — e a pessoa comum nunca precisa saber dessa divisão para pedir ajuda.

| Peça | Quem dá suporte | Como a pessoa percebe |
|---|---|---|
| Kernel, drivers, base | Projeto FreeBSD (fabricante) — 15.2 até 30/09/2027, série 15 até 31/12/2029 | Atualização pelo pkgbase traz a correção oficial |
| Nossa camada M1–M8 | Projeto P4UOS | Atualização com ponto de volta |
| Programa Linux/Windows | Quem fez o programa | Lista honesta diz o estado conhecido |
| Conta, arquivos, sincronização | A própria pessoa, com o manual | Mensagem simples e volta atrás |

Manutenção: acompanhar releases oficiais da base e suas **datas de suporte** (registradas em `versoes.md`; trocar a base antes do fim do suporte, pelo pkgbase com ponto de volta ZFS), reaplicar a camada, rodar a pirâmide de testes, atualizar lista honesta e medições, publicar só verde. Fim de vida de uma versão é declarado no changelog com caminho de atualização; nada some em silêncio. Empresa com suporte formal é futuro registrado, fora do escopo inicial.

```mermaid
sequenceDiagram
    participant P as Pessoa
    participant S as P4UOS
    participant F as Fabricante da base
    P->>S: problema aparece
    S->>S: é da nossa camada?
    alt nossa camada
        S-->>P: correção por atualização com volta atrás
    else base oficial
        S->>F: reportar ao fabricante
        F-->>S: correção oficial
        S-->>P: atualização simples
    end
```

