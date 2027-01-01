#!/usr/bin/env python3
# Conferência do projeto P33VOS, passo a passo:
# 1) gera docs/mapa-do-projeto.md com cobertura total de pastas/arquivos;
# 2) confere todos os links internos dos Markdown;
# 3) confere vazamento: nome do criador só na LICENSE, sem e-mail/credencial;
# 4) confere diagrama Mermaid em todo documento substantivo (D20/RF-64,
#    CHANGELOG excetuado) e a referência dos módulos M1–M8 (D21/RF-65):
#    nenhum M aparece sem nome — legenda logo após o título de cada arquivo;
# 5) confere as premissas oficiais (D23/RF-67/RF-68/RNF-19): pkgbase como
#    caminho principal e sessão Wayland nos documentos-chave, e nenhuma
#    premissa velha (pkgbase "ainda em evolução", sessão X11 prometida);
# 6) confere fork suave (sistema derivado) (D24) e bootloader amigável (D25):
#    camada/módulos separados, remendo mínimo excepcional e teste
#    automático a cada base nova nos documentos-chave.
# 7) confere defesa em camadas contra vírus (D30/RF-74/RI-32);
# 8) confere o conceitual refeito como centro (D32): seções canônicas
#    da etapa 4 presentes e sem duplicação;
# 9) confere sem loja (D31/RF-75/RI-33): M3 programas de fábrica,
#    pessoa comum confortável, nenhum promessa de loja/catálogo;
# 10) confere abertura simples em cada Markdown (D33): “Em uma frase” +
#    “Como ler” — simples para usar, fácil de entender, profundo p/ replicar;
# 11) confere sem marca de terceiro (D35) e Wine em Wayland direto por padrão (D34/RF-76/RI-34):
#    Xwayland automático só se exigir, escolha no contêiner, reteste;
# 12) confere porta do especialista (D38/RF-77/RI-35): casca lacrada,
#    usuário comum sem instalar na base, mensagem clara/cancelar/confirmação;
# 13) confere ZFS resiliente (D39/RF-78/RNF-22/RI-36): integridade,
#    desligamentos bruscos repetidos, ponto de volta e desempenho medido;
# 14) confere ambiente gráfico único e original (D40/RF-79/RNF-23/RI-37):
#    KDE oficial por baixo, identidade nossa do zero, conceito aprovado
#    tela por tela e captura real antes de publicar.
# 15) confere ícone discreto também na VM Debian (D44/RF-82):
#    sistema sabe/acompanha por trás, mesmo sinal único sem jargão.
# 16) confere Debian enxuto (D45/RF-83): base mínima sem desktop,
#    cerca de 220-330 MiB, compartilhada somente leitura, disco
#    esparso ZFS comprimido e dependências sob demanda.
# Se algo falhar, sai com erro claro — nunca "quase certo".
import re, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent

def arquivos():
    out = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=R, text=True).splitlines()
    return sorted(set(out + ["docs/mapa-do-projeto.md"]))

def gerar_mapa(files):
    desc = {"README.md": "visão geral, telas, faz/não faz, limitações",
            "LICENSE": "BSD 2-Clause", "AGENTS.md": "regras de replicação",
            "CHANGELOG.md": "histórico Keep a Changelog",
            ".gitignore": "artefatos fora do repo",
            "versoes.md": "versões fixadas com fonte e hash",
            "docs/arquitetura/modelo-sistema-proprio.md": "fork suave (sistema derivado), atualizações oficiais (D24)"}
    dirs = sorted({str(Path(f).parent) for f in files})
    # Referência dos módulos (D21): o mapa também nomeia cada M, com links.
    modulos = [
        ("M1", "Configuração", "ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta", "../src/m1-configuracao/README.md", "circuitos/01-boot-e-login.md"),
        ("M2", "Instalador", "telas guiadas que instalam o sistema (base por pkgbase) e criam a conta única comum", "../src/m2-instalador/README.md", "circuitos/02-instalador.md"),
        ("M3", "Programas", "poucos programas selecionados de fábrica, dos pacotes oficiais; sem loja — o resto entra por dois cliques da fonte oficial", "../src/m3-programas/README.md", "circuitos/05-atualizacao.md"),
        ("M4", "Atualizador", "atualizar tudo automaticamente pelo pkgbase, sem senha nem clique, com ponto de volta ZFS e volta atrás", "../src/m4-atualizador/README.md", "circuitos/05-atualizacao.md"),
        ("M5", "Guardião", "caixa isolada de cada programa e única porta do cofre (sincronização aprovada)", "../src/m5-guardiao/README.md", "circuitos/03-home-isolada-guardiao.md"),
        ("M6", "Perfil KDE", "desktop limpo em sessão Wayland (SDDM sob KWin Wayland), login e janela de elevação com frase simples; dois cliques abre", "../src/m6-perfil-kde/README.md", "circuitos/01-boot-e-login.md"),
        ("M7", "Linux invisível", "programa Linux (.deb) com dois cliques, em contêiner isolado", "../src/m7-linux/README.md", "circuitos/06-linux.md"),
        ("M8", "Compatibilidade isolada", "programa .exe/.msi com dois cliques, isolado, sem a pessoa ver o Wine; Wayland direto por padrão, Xwayland automático só se o programa exigir", "../src/m8-compatibilidade/README.md", "circuitos/08-compatibilidade.md"),
    ]
    legenda = " · ".join(f"[{c} — {n.split(' (')[0]}]({s})" for c, n, _, s, _ in modulos)
    L = ["# Mapa completo do projeto P33VOS", "",
         f"> **Referência dos módulos (M1–M8):** {legenda}. "
         "Tabela completa com função e circuito no [índice de circuitos](circuitos/README.md).", "",
         "> [!TIP]",
         "> **Em uma frase:** cada pasta e cada arquivo do projeto, o que é e para que serve, sem nada escondido.",
         "> **Como ler:** primeiro a ideia simples, depois o desenho, e só então a profundidade técnica — simples para usar, fácil de entender, profundo para replicar.", "",
         "Cada pasta e cada arquivo: o que é, para que serve, quem gera e se "
         "pode editar à mão. Gerado por `scripts/conferir-projeto.py`; "
         "cobertura conferida a cada entrega.", "",
         "## Referência dos módulos (M1–M8) — o que é cada M", "",
         "| Código | Módulo | Para que serve, em linguagem simples | Código-fonte | Circuito |",
         "|---|---|---|---|---|"]
    for c, n, funcao, s, circ in modulos:
        pasta = s.rsplit("/", 1)[0].removeprefix("../")
        L.append(f"| **{c}** | **{n}** | {funcao} | [`{pasta}/`]({s}) | [{circ}]({circ}) |")
    L += ["", "## Pastas", ""]
    for d in dirs:
        # .github não tem README de propósito: o GitHub o exibiria no lugar
        # do README principal da raiz; o guia da pasta é COMUNIDADE.md.
        L.append("- `.` — raiz limpa" if d == "." else
                 "- `.github/` — ver COMUNIDADE.md da pasta" if d == ".github" else
                 f"- `{d}/` — ver README da pasta")
    L += ["", "## Arquivos", "", "| Arquivo | O que é / para que serve | Editar à mão? |", "|---|---|---|"]
    for f in files:
        if f in desc: what = desc[f]
        elif f.endswith("README.md"): what = "guia da pasta"
        elif "/etapas/" in f: what = "documento de etapa da metodologia"
        elif "/arquitetura/" in f: what = "arquitetura e modelo de fork suave (sistema derivado)"
        elif "/circuitos/" in f: what = "circuito do projeto (parte dedicada)"
        elif "/governanca-e-qualidade/" in f: what = "governança e qualidade (grande empresa)"
        elif f.endswith(".png"): what = "arte conceitual própria (nunca substituir)"
        elif f.startswith("src/"): what = "módulo da nossa camada"
        elif f.startswith("scripts/"): what = "automação comentada em português"
        elif f.startswith(".github/"): what = "comunidade/CI"
        else: what = "documentação do projeto"
        edit = "não — gerado por script" if f == "docs/mapa-do-projeto.md" else "sim"
        L.append(f"| `{f}` | {what} | {edit} |")
    L += ["", "## O projeto em um desenho", "", "```mermaid", "flowchart TB",
          '    R["Raiz: README, AGENTS, LICENSE"] --> D["docs: etapas, circuitos, manual"]',
          '    R --> S["src: M1 Configuração · M2 Instalador (pkgbase) · M3 Programas · M4 Atualizador (pkgbase)<br/>M5 Guardião · M6 Perfil KDE (Wayland) · M7 Linux invisível · M8 compatibilidade isolada (Wayland direto; Xwayland automático)"]',
          '    R --> A["assets: artes próprias"]',
          '    D --> C["circuitos 00–09 com diagramas"]',
          '    S --> B["Base FreeBSD oficial — correção troca a base"]',
          "```", "",
          f"Total: {len(files)} arquivos, {len(dirs)} pastas (contando a raiz). "
          "Fora do repositório de propósito: `build/` e ISO (asset de release, sem compactar)."]
    (R / "docs/mapa-do-projeto.md").write_text("\n".join(L) + "\n")
    return dirs

def conferir_links(files):
    total, quebrados = 0, []
    for f in files:
        if not f.endswith(".md"): continue
        texto = (R / f).read_text(errors="ignore")
        for alvo in re.findall(r"\]\(([^)]+)\)", texto):
            alvo = alvo.split("#")[0].strip()
            if not alvo or alvo.startswith(("http://", "https://", "mailto:")): continue
            total += 1
            if not (R / f).parent.joinpath(alvo).resolve().exists():
                quebrados.append(f"{f} -> {alvo}")
    return total, quebrados

def conferir_vazamento(files):
    problemas = []
    for f in files:
        if f == "LICENSE" or f.endswith(".png"): continue
        texto = (R / f).read_text(errors="ignore")
        if "Carlos "+"Bezerra" in texto or "CD"+"XL" in texto:
            problemas.append(f"{f}: nome/chave do criador fora da LICENSE")
        if re.search(r"[\w.]+@gmail\.com", texto):
            problemas.append(f"{f}: e-mail pessoal")
    return problemas

def conferir_diagramas(files):
    # D20/RF-64: documento substantivo sem diagrama não passa.
    return [f"{f}: sem diagrama Mermaid" for f in files
            if f.endswith(".md") and f != "CHANGELOG.md"
            and "```mermaid" not in (R / f).read_text(errors="ignore")]

def conferir_premissas(files):
    # D23/RF-67/RF-68/RNF-19: premissa velha em documento é defeito.
    problemas = []
    velhas = ["\u201cpkgbase\u201d, ainda em evolução",
              "sessão X11 desde o nascimento",
              "freebsd-update como caminho principal de instalação"]
    chave = ["AGENTS.md", "README.md", "versoes.md",
             "docs/etapas/etapa-02-pesquisa.md",
             "docs/etapas/etapa-03-requisitos.md",
             "docs/circuitos/02-instalador.md",
             "docs/circuitos/05-atualizacao.md",
             "docs/circuitos/01-boot-e-login.md",
             "docs/circuitos/08-compatibilidade.md"]
    for f in files:
        if not f.endswith(".md"): continue
        texto = (R / f).read_text(errors="ignore")
        for v in velhas:
            if v in texto:
                problemas.append(f"{f}: premissa velha: {v}")
    for f in chave:
        texto = (R / f).read_text(errors="ignore")
        for termo in ("pkgbase", "Wayland"):
            if termo not in texto:
                problemas.append(f"{f}: sem premissa oficial {termo} (D23)")
    return problemas

def conferir_sistema_proprio(files):
    # D24/RF-69/RF-70: modelo em fork suave presente nos documentos-chave.
    chave = ["AGENTS.md", "README.md",
             "docs/arquitetura/modelo-sistema-proprio.md",
             "docs/etapas/etapa-03-requisitos.md",
             "docs/etapas/etapa-04-projeto-conceitual.md",
             "docs/etapas/etapa-05-projeto-logico.md",
             "docs/circuitos/05-atualizacao.md",
             "docs/circuitos/07-contratos-e-fronteiras.md"]
    problemas = []
    for f in chave:
        texto = (R / f).read_text(errors="ignore")
        for termo in ("D24", "fork suave", "módulo", "remendo mínimo", "teste automático"):
            if termo not in texto:
                problemas.append(f"{f}: sem modelo de fork suave {termo} (D24/D27)")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            if "sem fork" in (R / f).read_text(errors="ignore"):
                problemas.append(f"{f}: nomenclatura antiga 'sem fork' (D27: fork suave)")
    # D25/RF-71: bootloader amigável presente e artes atuais ligadas.
    for f in ("README.md", "AGENTS.md", "docs/circuitos/01-boot-e-login.md",
              "docs/etapas/etapa-03-requisitos.md"):
        txt = (R / f).read_text(errors="ignore")
        for termo in ("bootloader amigável", "Esc", "menu simples"):
            if termo not in txt:
                problemas.append(f"{f}: sem bootloader amigável {termo} (D25)")
    for arte in ("assets/conceito/circuito-completo-v6.png",
                 "assets/conceito/bootloader-amigavel-v2.png"):
        if not (R / arte).exists() or arte not in (R / "README.md").read_text(errors="ignore"):
            problemas.append(f"{arte}: arte atual ausente ou sem link no README")
    # D26/RF-72: ciclo de vida seguro das bases Linux.
    for f in ("README.md", "AGENTS.md", "docs/circuitos/06-linux.md",
              "docs/etapas/etapa-03-requisitos.md", "src/m7-linux/README.md"):
        txt = " ".join((R / f).read_text(errors="ignore").lower().replace("*","").replace(":","").replace(".","").split())
        for termo in ("origem oficial verificada", "correção crítica",
                      "ponto de volta", "nunca vm velha vulnerável esquecida"):
            if termo not in txt:
                problemas.append(f"{f}: sem ciclo bases Linux {termo} (D26)")
    # D28/RF-73: fork suave simples + VM Linux só com Debian.
    for f in ("README.md", "AGENTS.md", "docs/circuitos/06-linux.md",
              "docs/arquitetura/modelo-sistema-proprio.md",
              "docs/etapas/etapa-03-requisitos.md"):
        txt = (R / f).read_text(errors="ignore")
        for termo in ("D28", "só com Debian", "sem mexer no kernel no começo"):
            if termo not in txt and not (f.endswith("etapa-03-requisitos.md") and termo == "D28"):
                problemas.append(f"{f}: sem fork simples/só Debian {termo} (D28)")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            for linha in (R / f).read_text(errors="ignore").splitlines():
                if ("outra distribuição" in linha or "outro formato" in linha) and "fora do" not in linha and "prometer" not in linha and "recebe explicação simples" not in linha:
                    problemas.append(f"{f}: promessa atual outra distribuição/outro formato fora do desenho inicial (D28): {linha.strip()[:80]}")
    return problemas

def conferir_defesa_camadas(files):
    # D30/RF-74/RI-32: defesa em camadas presente; promessa absoluta proibida.
    problemas = []
    chave = ["AGENTS.md", "README.md", "docs/etapas/etapa-03-requisitos.md",
             "docs/circuitos/09-contas-e-seguranca.md",
             "docs/governanca-e-qualidade/seguranca-e-privacidade.md",
             "docs/manual/README.md"]
    for f in chave:
        txt = (R / f).read_text(errors="ignore")
        for termo in ("D30", "defesa em camadas", "impossível absoluto não existe",
                      "vírus preso"):
            if termo.lower() not in txt.lower():
                problemas.append(f"{f}: sem defesa em camadas {termo} (D30)")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            for linha in (R / f).read_text(errors="ignore").splitlines():
                low = linha.lower()
                if ("impossível de invadir" in low or "impossível de ser invadido" in low) and "não" not in low and "nunca" not in low and "prometer" not in low:
                    problemas.append(f"{f}: promessa absoluta proibida (D30/RI-32): {linha.strip()[:80]}")
    return problemas

def conferir_sem_loja(files):
    # D31/RF-75/RI-33: sem loja/catálogo/servidor/curadoria nossos.
    problemas = []
    chave = ["AGENTS.md", "README.md", "docs/etapas/etapa-03-requisitos.md",
             "docs/manual/README.md", "src/m3-programas/README.md"]
    for f in chave:
        txt = (R / f).read_text(errors="ignore")
        for termo in ("D31", "sem loja", "pessoa comum confortável"):
            if termo.lower() not in txt.lower() and not (f.endswith("m3-programas/README.md") and "confortável" in termo):
                problemas.append(f"{f}: sem decisão sem loja {termo} (D31)")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            for linha in (R / f).read_text(errors="ignore").splitlines():
                low = linha.lower()
                if "loja" in low and not any(x in low for x in ("sem loja", "não há loja", "nem loja", "nunca exigir terminal, loja", "sem catálogo")):
                    problemas.append(f"{f}: promessa de loja proibida (D31/RI-33): {linha.strip()[:80]}")
    return problemas

def conferir_conceitual(files):
    # D32: etapa 4 é o centro do projeto, estrutura canônica sem duplicação.
    f = "docs/etapas/etapa-04-projeto-conceitual.md"
    txt = (R / f).read_text(errors="ignore")
    problemas = []
    for termo in ("D32", "Sumário executivo", "Princípios que mandam",
                  "Modelo de domínio", "Defesa em camadas",
                  "Compatibilidade sem loja", "Matriz de viabilidade honesta",
                  "Rastreabilidade, entrega e aprovação", "UC-11"):
        if termo not in txt:
            problemas.append(f"{f}: sem seção canônica {termo} (D32)")
    titulos = [l for l in txt.splitlines() if l.startswith("## ")]
    for titulo in set(titulos):
        if titulos.count(titulo) > 1 and "Referência dos módulos" not in titulo:
            problemas.append(f"{f}: seção duplicada {titulo} (D32)")
    return problemas

def conferir_abertura_simples(files):
    # D33: cada Markdown abre simples (“Em uma frase” + “Como ler”).
    return [f"{f}: sem abertura simples D33" for f in files
            if f.endswith(".md")
            and ("**Em uma frase:**" not in (R / f).read_text(errors="ignore")
                 or "**Como ler:**" not in (R / f).read_text(errors="ignore"))]

def conferir_wine_wayland(files):
    # D34/RF-76/RI-34: direto é padrão; ponte é reserva automática invisível.
    problemas = []
    chave = ["AGENTS.md", "README.md", "docs/circuitos/08-compatibilidade.md",
             "docs/etapas/etapa-03-requisitos.md", "src/m8-compatibilidade/README.md"]
    for f in chave:
        txt = (R / f).read_text(errors="ignore").lower()
        for termo in ("wayland direto por padrão", "xwayland automático"):
            if termo not in txt:
                problemas.append(f"{f}: sem Wine Wayland direto {termo} (D34)")
    circuito = (R / "docs/circuitos/08-compatibilidade.md").read_text(errors="ignore").lower()
    for termo in ("primeira abertura", "guardada no contêiner",
                  "atualização do wine", "nunca vê nem"):
        if termo not in circuito:
            problemas.append(f"docs/circuitos/08-compatibilidade.md: sem detecção D34 {termo}")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            for linha in (R / f).read_text(errors="ignore").splitlines():
                low = linha.lower()
                if ("janela via **xwayland**" in low or "wine via xwayland" in low
                        or "xwayland como padrão" in low and "nunca" not in low
                        and "não" not in low and "rejeitada" not in low):
                    problemas.append(f"{f}: padrão Xwayland proibido (D34/RI-34): {linha.strip()[:80]}")
    return problemas

def conferir_sem_marca_terceiro(files):
    # D35: marca de terceiro nunca como referencia de simplicidade.
    problemas=[]
    marcas=["Win"+"dows","Micro"+"soft","mac"+"OS","Ap"+"ple","Ed"+"ge","Roc"+"ky","."+"rpm","Pure"+"OS","iNav"+"4U","conceito-"+"sistema","m8-"+"exe","08-"+"exe"]
    for f in files:
        if any(m.lower() in f.lower() for m in marcas):
            problemas.append(f"{f}: caminho com marca de terceiro (D35)")
        if f.endswith(".png"): continue
        texto=(R/f).read_text(errors="ignore")
        for m in marcas:
            if m.lower() in texto.lower():
                problemas.append(f"{f}: marca de terceiro como referencia (D35)")
    for arte in ("assets/conceito/circuito-completo-v6.png","assets/conceito/conceito-p33vos-v4.png"):
        if arte not in files:
            problemas.append(f"{arte}: arte atual sem marca ausente (D35)")
    return problemas

def conferir_referencia_modulos(files):
    # D21/RF-65: todo Markdown nomeia os módulos logo após o título.
    return [f"{f}: sem a referência dos módulos M1–M8" for f in files
            if f.endswith(".md")
            and "Referência dos módulos (M1–M8)" not in (R / f).read_text(errors="ignore")]


def conferir_porta_especialista(files):
    # D38: base e casca lacrada; porta tecnica deliberada do especialista.
    problemas=[]
    chave=("AGENTS.md","README.md","docs/circuitos/09-contas-e-seguranca.md",
           "docs/etapas/etapa-03-requisitos.md","docs/etapas/etapa-04-projeto-conceitual.md",
           "docs/manual/README.md","docs/governanca-e-qualidade/seguranca-e-privacidade.md")
    for f in chave:
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("porta do especialista","casca lacrada","cancelar visível","confirmação expressa"):
            if termo not in texto:
                problemas.append(f"{f}: sem porta do especialista D38 ({termo})")
    return problemas

def conferir_zfs_resiliente(files):
    # D39: diferencial presente e sem promessa absoluta/backup.
    problemas=[]
    chave=("AGENTS.md","README.md","docs/etapas/etapa-03-requisitos.md",
           "docs/etapas/etapa-04-projeto-conceitual.md",
           "docs/circuitos/00-circuito-geral.md","docs/circuitos/01-boot-e-login.md",
           "docs/circuitos/02-instalador.md","docs/circuitos/05-atualizacao.md",
           "docs/circuitos/07-contratos-e-fronteiras.md","docs/circuitos/09-contas-e-seguranca.md",
           "docs/manual/README.md","docs/governanca-e-qualidade/seguranca-e-privacidade.md")
    for f in chave:
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("d39","zfs resiliente","desligamentos bruscos repetidos",
                      "último estado íntegro","ponto de volta",
                      "desempenho medido","publicado por entrega"):
            if termo not in texto:
                problemas.append(f"{f}: sem ZFS resiliente D39 ({termo})")
    return problemas

def conferir_ambiente_grafico(files):
    # D40: identidade visual original sobre o KDE oficial.
    problemas=[]
    chave=("AGENTS.md","README.md","docs/etapas/etapa-03-requisitos.md",
           "docs/etapas/etapa-04-projeto-conceitual.md",
           "docs/circuitos/01-boot-e-login.md","docs/manual/README.md",
           "src/m6-perfil-kde/README.md")
    for f in chave:
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("d40","ambiente gráfico único e original","kde oficial",
                      "ícones originais","tela por tela","captura real",
                      "antes de publicar"):
            if termo not in texto:
                problemas.append(f"{f}: sem ambiente gráfico original D40 ({termo})")
    return problemas

def conferir_codinome(files):
    # D41: P33VOS e codinome forte; nome oficial elegante em aberto.
    problemas=[]
    for f in ("README.md","AGENTS.md","docs/etapas/etapa-04-projeto-conceitual.md","docs/manual/README.md"):
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("p33vos","codinome forte","nome oficial elegante","em aberto","checagem formal de marca"):
            if termo not in texto:
                problemas.append(f"{f}: sem codinome forte D41 ({termo})")
    return problemas

def conferir_atualizacao_automatica(files):
    # D42: atualizacao total sem senha e Debian ja na instalacao.
    problemas=[]
    chave=("AGENTS.md","README.md","docs/etapas/etapa-03-requisitos.md",
           "docs/etapas/etapa-04-projeto-conceitual.md",
           "docs/circuitos/02-instalador.md","docs/circuitos/05-atualizacao.md",
           "docs/circuitos/06-linux.md","docs/circuitos/fluxograma-completo.md",
           "docs/manual/README.md","src/m4-atualizador/README.md","src/m7-linux/README.md")
    for f in chave:
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("d42","rf-80","atualização automática total","sem senha","base freebsd","programas oficiais instalados","vm debian","ciclos separados","ponto de volta","já vem junto","pronta de fábrica","primeiro `.deb`"):
            if termo not in texto:
                problemas.append(f"{f}: sem atualizacao automatica D42 ({termo})")
    proibidas=("atualizar com um clique","atualização com um clique","baixada só no primeiro uso","base debian continua fora da iso","iso sem a base","sem baixar base debian")
    for f in files:
        if f=="CHANGELOG.md" or not f.endswith(".md"):
            continue
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in proibidas:
            if termo in texto:
                problemas.append(f"{f}: frase superada por D42 ({termo})")
    return problemas

def conferir_icone_discreto(files):
    # D43: icone discreto de atualizacao ao lado do relogio.
    problemas=[]
    chave=("AGENTS.md","README.md","docs/etapas/etapa-03-requisitos.md",
           "docs/etapas/etapa-04-projeto-conceitual.md",
           "docs/circuitos/01-boot-e-login.md","docs/circuitos/05-atualizacao.md",
           "docs/circuitos/fluxograma-completo.md","docs/manual/README.md",
           "src/m4-atualizador/README.md","src/m6-perfil-kde/README.md")
    for f in chave:
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("d43","rf-81","ícone","ao lado do relógio","poucos segundos","parte inferior","bem escondido","sem roubar o foco","desaparece ao terminar"):
            if termo not in texto:
                problemas.append(f"{f}: sem icone discreto D43 ({termo})")
    return problemas

def conferir_icone_debian(files):
    # D44: mesmo icone discreto tambem na atualizacao da VM Debian.
    problemas=[]
    chave=("AGENTS.md","README.md","docs/etapas/etapa-03-requisitos.md",
           "docs/etapas/etapa-04-projeto-conceitual.md",
           "docs/circuitos/05-atualizacao.md","docs/circuitos/06-linux.md",
           "docs/circuitos/fluxograma-completo.md","docs/manual/README.md",
           "src/m4-atualizador/README.md","src/m6-perfil-kde/README.md",
           "src/m7-linux/README.md")
    for f in chave:
        texto=" ".join((R/f).read_text(errors="ignore").lower().split())
        for termo in ("d44","rf-82","vm debian","precisa atualizar","acompanha o andamento","mesmo sinal único","um único ícone","ao lado do relógio","poucos segundos","parte inferior","bem escondido","sem roubar o foco","desaparece ao terminar","palavra técnica"):
            if termo not in texto:
                problemas.append(f"{f}: sem icone Debian D44 ({termo})")
    return problemas

def conferir_debian_enxuto(files):
    # D45/RF-83: Debian enxuto presente nos documentos-chave.
    chave = ["AGENTS.md", "README.md", "CHANGELOG.md",
             "docs/circuitos/02-instalador.md",
             "docs/circuitos/05-atualizacao.md",
             "docs/circuitos/06-linux.md",
             "docs/circuitos/fluxograma-completo.md",
             "docs/etapas/etapa-01-ideia-e-objetivo.md",
             "docs/etapas/etapa-02-pesquisa.md",
             "docs/etapas/etapa-03-requisitos.md",
             "docs/etapas/etapa-04-projeto-conceitual.md",
             "docs/etapas/etapa-05-projeto-logico.md",
             "docs/etapas/etapa-06-projeto-fisico.md",
             "docs/etapas/etapa-07-planejamento.md",
             "docs/manual/README.md",
             "src/m2-instalador/README.md",
             "src/m4-atualizador/README.md",
             "src/m7-linux/README.md",
             "tests/README.md"]
    problemas = []
    for f in chave:
        txt = (R / f).read_text(errors="ignore")
        for termo in ("D45", "RF-83", "220–330 MiB", "sem desktop",
                      "somente leitura", "esparso", "sob demanda"):
            if termo not in txt:
                problemas.append(f"{f}: sem Debian enxuto D45 ({termo})")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            txt = (R / f).read_text(errors="ignore")
            if "compressão/deduplicação" in txt:
                problemas.append(f"{f}: deduplicação como padrão, superado por D45")
    return problemas


def conferir_home_decisoes(files):
    # D46/RF-84: cinco decisões da home isolada nos documentos-chave.
    chave = ["AGENTS.md", "README.md", "CHANGELOG.md",
             "docs/conceito/home-isolada.md",
             "docs/circuitos/03-home-isolada-guardiao.md",
             "docs/circuitos/04-sincronizacao.md",
             "docs/circuitos/fluxograma-completo.md",
             "docs/etapas/etapa-03-requisitos.md",
             "docs/etapas/etapa-04-projeto-conceitual.md",
             "docs/etapas/etapa-05-projeto-logico.md",
             "docs/manual/README.md",
             "src/m5-guardiao/README.md",
             "src/m6-perfil-kde/README.md",
             "tests/README.md"]
    problemas = []
    for f in chave:
        texto = " ".join((R / f).read_text(errors="ignore").lower().split())
        for termo in ("d46", "rf-84", "30 dias", "arrependimento",
                      "privilégios por programa", "primeira vez",
                      "microfone", "revog", "limite de espaço flexível",
                      "pontos de volta", "tempo indefinido",
                      "sem isolamento", "permissão expressa",
                      "cancelar visível"):
            if termo not in texto:
                problemas.append(f"{f}: sem decisões da home D46 ({termo})")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            txt = (R / f).read_text(errors="ignore")
            if "decisões em aberto (para o criador" in txt or "portas futuras" in txt.lower():
                problemas.append(f"{f}: decisão da home ainda em aberto, superado por D46")
    return problemas

def conferir_pontos_pontuais(files):
    # D47/RF-85: ponto de volta só em mudança real, nunca por boot/calendário.
    chave = ["AGENTS.md", "README.md", "CHANGELOG.md",
             "docs/conceito/home-isolada.md",
             "docs/circuitos/03-home-isolada-guardiao.md",
             "docs/circuitos/05-atualizacao.md",
             "docs/circuitos/fluxograma-completo.md",
             "docs/etapas/etapa-03-requisitos.md",
             "docs/etapas/etapa-04-projeto-conceitual.md",
             "docs/etapas/etapa-05-projeto-logico.md",
             "docs/manual/README.md", "src/m4-atualizador/README.md",
             "src/m5-guardiao/README.md", "tests/README.md"]
    problemas = []
    for f in chave:
        texto = " ".join((R / f).read_text(errors="ignore").lower().split())
        for termo in ("d47", "rf-85", "pontuais", "mudança real",
                      "ligar o computador", "economizar espaço", "30 dias"):
            if termo not in texto:
                problemas.append(f"{f}: sem pontos pontuais D47 ({termo})")
    return problemas


def conferir_aprovacao_conceitual(files):
    # D48: conceitual atual aprovado em 2027-01-01, só o conceitual;
    # etapas 5-7 e criação esperando "pode" separado.
    chave = ["AGENTS.md", "README.md", "CHANGELOG.md",
             "docs/etapas/README.md",
             "docs/etapas/etapa-04-projeto-conceitual.md",
             "docs/etapas/etapa-07-planejamento.md",
             "docs/manual/README.md",
             "docs/circuitos/fluxograma-completo.md"]
    problemas = []
    for f in chave:
        texto = " ".join((R / f).read_text(errors="ignore").lower().split())
        for termo in ("d48", "2027-01-01", "só o",
                      "criação ainda não", "etapas 5–7", "separado"):
            if termo not in texto:
                problemas.append(f"{f}: sem aprovação conceitual D48 ({termo})")
    for f in files:
        if f.endswith(".md") and f != "CHANGELOG.md":
            txt = (R / f).read_text(errors="ignore")
            for velha in ("versão atual aguardando leitura",
                          "versão atual aguarda leitura",
                          "criação continua esperando leitura",
                          "criação espera o\ncriador ler"):
                if velha in txt:
                    problemas.append(f"{f}: estado antigo pré-D48 ({velha})")
    return problemas

if __name__ == "__main__":
    files = arquivos()
    dirs = gerar_mapa(files)
    total, quebrados = conferir_links(files)
    vaz = conferir_vazamento(files) + conferir_referencia_modulos(files) + conferir_diagramas(files) + conferir_premissas(files) + conferir_sistema_proprio(files) + conferir_defesa_camadas(files) + conferir_sem_loja(files) + conferir_conceitual(files) + conferir_abertura_simples(files) + conferir_wine_wayland(files) + conferir_sem_marca_terceiro(files) + conferir_codinome(files) + conferir_porta_especialista(files) + conferir_zfs_resiliente(files) + conferir_ambiente_grafico(files) + conferir_atualizacao_automatica(files) + conferir_icone_discreto(files) + conferir_icone_debian(files) + conferir_debian_enxuto(files) + conferir_home_decisoes(files) + conferir_pontos_pontuais(files) + conferir_aprovacao_conceitual(files)
    print(f"arquivos={len(files)} pastas={len(dirs)} links={total} quebrados={len(quebrados)} vazamento={len(vaz)}")
    for q in quebrados + vaz: print("PROBLEMA:", q)
    sys.exit(1 if quebrados or vaz else 0)
