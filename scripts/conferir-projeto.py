#!/usr/bin/env python3
# Conferência do projeto P4UOS, passo a passo:
# 1) gera docs/mapa-do-projeto.md com cobertura total de pastas/arquivos;
# 2) confere todos os links internos dos Markdown;
# 3) confere vazamento: nome do criador só na LICENSE, sem e-mail/credencial;
# 4) confere diagrama Mermaid em todo documento substantivo (D20/RF-64,
#    CHANGELOG excetuado) e a referência dos módulos M1–M8 (D21/RF-65):
#    nenhum M aparece sem nome — legenda logo após o título de cada arquivo.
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
            "versoes.md": "versões fixadas com fonte e hash"}
    dirs = sorted({str(Path(f).parent) for f in files})
    # Referência dos módulos (D21): o mapa também nomeia cada M, com links.
    modulos = [
        ("M1", "Camada de configuração", "ajustes prontos sobre a base oficial: boot silencioso, política de contas e elevação curta", "../src/m1-configuracao/README.md", "circuitos/01-boot-e-login.md"),
        ("M2", "Instalador gráfico", "telas guiadas que instalam o sistema e criam a conta única comum", "../src/m2-instalador/README.md", "circuitos/02-instalador.md"),
        ("M3", "Loja (opcional)", "descobrir, instalar e remover programas com um clique pelos canais oficiais", "../src/m3-loja/README.md", "circuitos/05-atualizacao.md"),
        ("M4", "Atualizador", "atualizar com um clique, com ponto de volta e volta atrás", "../src/m4-atualizador/README.md", "circuitos/05-atualizacao.md"),
        ("M5", "Guardião da home isolada", "caixa isolada de cada programa e única porta do cofre (sincronização aprovada)", "../src/m5-guardiao/README.md", "circuitos/03-home-isolada-guardiao.md"),
        ("M6", "Perfil KDE (desktop e login)", "desktop limpo, login e janela de elevação com frase simples; dois cliques abre", "../src/m6-perfil-kde/README.md", "circuitos/01-boot-e-login.md"),
        ("M7", "Linux por VM invisível", "programa Linux (.deb/.rpm) com dois cliques, em contêiner isolado", "../src/m7-linux/README.md", "circuitos/06-linux.md"),
        ("M8", "Windows por Wine invisível", "programa Windows (.exe/.msi) com dois cliques, isolado, sem ver o Wine", "../src/m8-windows/README.md", "circuitos/08-windows.md"),
    ]
    legenda = " · ".join(f"[{c} — {n.split(' (')[0]}]({s})" for c, n, _, s, _ in modulos)
    L = ["# Mapa completo do projeto P4UOS", "",
         f"> **Referência dos módulos (M1–M8):** {legenda}. "
         "Tabela completa com função e circuito no [índice de circuitos](circuitos/README.md).", "",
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
          '    R --> S["src: M1 Configuração · M2 Instalador · M3 Loja · M4 Atualizador<br/>M5 Guardião · M6 Perfil KDE · M7 Linux invisível · M8 Wine invisível"]',
          '    R --> A["assets: artes próprias"]',
          '    D --> C["circuitos 00–09 com diagramas"]',
          '    S --> B["Base FreeBSD oficial intocada"]',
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

def conferir_referencia_modulos(files):
    # D21/RF-65: todo Markdown nomeia os módulos logo após o título.
    return [f"{f}: sem a referência dos módulos M1–M8" for f in files
            if f.endswith(".md")
            and "Referência dos módulos (M1–M8)" not in (R / f).read_text(errors="ignore")]

if __name__ == "__main__":
    files = arquivos()
    dirs = gerar_mapa(files)
    total, quebrados = conferir_links(files)
    vaz = conferir_vazamento(files) + conferir_referencia_modulos(files) + conferir_diagramas(files)
    print(f"arquivos={len(files)} pastas={len(dirs)} links={total} quebrados={len(quebrados)} vazamento={len(vaz)}")
    for q in quebrados + vaz: print("PROBLEMA:", q)
    sys.exit(1 if quebrados or vaz else 0)
