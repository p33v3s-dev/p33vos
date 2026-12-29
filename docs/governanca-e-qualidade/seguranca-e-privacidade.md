# Segurança e privacidade

> **Referência dos módulos (M1–M8):** [M1 — Configuração](../../src/m1-configuracao/README.md) · [M2 — Instalador](../../src/m2-instalador/README.md) · [M3 — Programas](../../src/m3-programas/README.md) · [M4 — Atualizador](../../src/m4-atualizador/README.md) · [M5 — Guardião](../../src/m5-guardiao/README.md) · [M6 — Perfil KDE](../../src/m6-perfil-kde/README.md) · [M7 — Linux invisível](../../src/m7-linux/README.md) · [M8 — Compatibilidade isolada](../../src/m8-compatibilidade/README.md). Tabela completa com função e circuito no [índice de circuitos](../circuitos/README.md).

> [!TIP]
> **Em uma frase:** seus dados não saem sem sua ação explícita; programa nenhum manda no sistema.
> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.

Princípios: menor poder sempre, isolamento por padrão, nenhum dado sai da máquina sem ação explícita da pessoa, e limite declarado em vez de promessa. Segurança para compreender e defender, nunca atacar.

- **Contas:** usuário comum no dia a dia, elevação curta com frase simples, `root` sem login direto (circuito 09).
- **Isolamento:** cada programa na sua caixa, home oficial como cofre, sincronização só aprovada (circuitos 03/04).
- **Pacotes de fora:** `.deb`/`.exe`/`.msi` nascem isolados, sem admin, removíveis com o contêiner (circuitos 06/08). Janela de programa X11 antigo roda via Xwayland; Wine roda em Wayland direto por padrão, com Xwayland automático só se o programa exigir na sessão Wayland, com captura/compartilhamento de tela provados na lista honesta antes de anunciar (RF-68) — nada de captura escondida como “funciona”.
- **Rede e telemetria:** nenhum envio escondido; o que conecta, conecta por função visível (atualizar, baixar base no primeiro uso) e está listado no manual.
- **Segredos:** senha é da pessoa, nunca no repositório, nunca pedida em chat; nome/dado pessoal fora dos documentos públicos, exceção só a LICENSE.
- **Correção oficial:** brecha corrigida pelo fabricante entra trocando a base e reaplicando nossas peças com teste automático; peça nossa incompatível é corrigida, desligada com aviso ou removida, nunca vira motivo para ficar vulnerável (D24/RI-28).
- **Incidente:** vazamento ou quebra de isolamento é avisado ao criador imediatamente, com contenção (voltar atrás/desativar caminho) antes de qualquer explicação longa.

```mermaid
flowchart TB
    P["Pessoa"] -->|"senha só no momento certo"| E["Elevação curta"]
    A["Programa"] --> C["Caixa isolada<br/>sem admin"]
    C -.->|"só sincronização aprovada"| H["Home oficial — cofre"]
    C -.->|"nunca direto"| S["Sistema e outras caixas"]
```

Base Linux sem suporte, com correção crítica pendente ou origem não verificada é risco ativo: bloqueia instalação nova, avisa em frase simples e entra em reconstrução segura (D26).

## Defesa em camadas contra vírus (D30/RF-74)

**Impossível absoluto não existe** e nunca será prometido. A promessa é
**vírus preso sem comprometer o sistema**, mesmo se o usuário leigo
instalar: programa de fora nasce isolado sem home oficial, sem admin e sem
tocar na base lacrada; desinstalar remove o contêiner e o vírus junto;
elevação só no momento certo; ponto de volta limpo automático; atualização
oficial rápida sem segurar correção. Isolamento reduz estrago, **não é
antivírus**; arquivo aprovado para sincronizar continua decisão da pessoa.

```mermaid
flowchart LR
    V["Vírus instalado<br/>pelo leigo"] --> C["Caixa isolada"]
    C -.->|"barrado"| H[("Cofre")]
    C -.->|"barrado"| B["Base lacrada"]
    C --> R["Remover contêiner<br/>= remover vírus"]
    B --> A["Atualização oficial rápida"]
```

## Porta do especialista: base é casca lacrada (D38/RF-77)

Usuário comum não instala nada na base FreeBSD (casca lacrada; tudo isolado por cima). Pessoa experiente só por caminho técnico deliberado, com ação humana consciente que nenhum programa/vírus explora sozinho, mensagem clara com risco e cancelar visível, confirmação expressa, registro e ponto de volta. Sem confirmação expressa, nada entra.
