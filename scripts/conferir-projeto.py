#!/usr/bin/env python3
# Conferência do projeto P4UOS, passo a passo:
# 1) gera docs/mapa-do-projeto.md com cobertura total de pastas/arquivos;
# 2) confere todos os links internos dos Markdown;
# 3) confere vazamento: nome do criador só na LICENSE, sem e-mail/credencial.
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
    L = ["# Mapa completo do projeto P4UOS", "",
         "Cada pasta e cada arquivo: o que é, para que serve, quem gera e se "
         "pode editar à mão. Gerado por `scripts/conferir-projeto.py`; "
         "cobertura conferida a cada entrega.", "", "## Pastas", ""]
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
        elif f.endswith(".png"): what = "arte conceitual própria (nunca substituir)"
        elif f.startswith("src/"): what = "módulo da nossa camada"
        elif f.startswith("scripts/"): what = "automação comentada em português"
        elif f.startswith(".github/"): what = "comunidade/CI"
        else: what = "documentação do projeto"
        edit = "não — gerado por script" if f == "docs/mapa-do-projeto.md" else "sim"
        L.append(f"| `{f}` | {what} | {edit} |")
    L += ["", "## O projeto em um desenho", "", "```mermaid", "flowchart TB",
          '    R["Raiz: README, AGENTS, LICENSE"] --> D["docs: etapas, circuitos, manual"]',
          '    R --> S["src: módulos M1–M8"]',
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

if __name__ == "__main__":
    files = arquivos()
    dirs = gerar_mapa(files)
    total, quebrados = conferir_links(files)
    vaz = conferir_vazamento(files)
    print(f"arquivos={len(files)} pastas={len(dirs)} links={total} quebrados={len(quebrados)} vazamento={len(vaz)}")
    for q in quebrados + vaz: print("PROBLEMA:", q)
    sys.exit(1 if quebrados or vaz else 0)
