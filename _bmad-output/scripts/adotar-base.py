#!/usr/bin/env python3
"""Leva esta base (skills, instruções e questionário) para um projeto existente.

    python3 adotar-base.py CAMINHO_DO_PROJETO [--simular] [--nome N] [--usuario U]

Copia somente o que o Git da base rastreia e NUNCA sobrescreve um arquivo do destino.
No Windows, use `python` no lugar de `python3`.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
ORIGENS = (
    ".agents", ".claude", ".opencode", "_bmad", ".editorconfig", "skills-lock.json",
    "AGENTS.md", "CLAUDE.md", "licencas", "_bmad-output/orchestrators-guide.md",
    "_bmad-output/scripts/project-init-questionnaire.py",
    "_bmad-output/scripts/diagnostico-linux.sh",
    "_bmad-output/scripts/diagnostico-windows.ps1",
    "_bmad-output/scripts/opencode-github.sh",
)
# na base a pasta é licencas/; no projeto ela não pode parecer a licença dele
RENOMEAR = {"licencas/": "licencas-da-base/"}
CONFIGURACOES = (
    "_bmad/config.toml", "_bmad/config.user.toml",
    "_bmad/core/config.yaml", "_bmad/bmm/config.yaml",
)
MARCA = "# BMad: arquivos locais desta máquina"
IGNORAR = (
    MARCA, ".claude/settings.local.json", ".claude/worktrees/", "_bmad/render/",
    "**/skills/impeccable/scripts/bin/", "**/skills/asd-ste100/references/*.pdf", ".bmad-loop/runs/", ".bmad-loop/cache/",
    ".bmad-loop/policy.toml", "__pycache__/",
)


def rastreados():
    resultado = subprocess.run(
        ["git", "-C", str(BASE), "ls-files", "-z", "--", *ORIGENS],
        capture_output=True, check=True,
    )
    return [nome for nome in resultado.stdout.decode("utf-8").split("\0") if nome]


def no_destino(nome):
    for origem, novo in RENOMEAR.items():
        if nome.startswith(origem):
            return novo + nome[len(origem):]
    return nome


def sem_loops(ajustes):
    """Tira os hooks de loop (`bmad-loop`/`waves relay`): trazem o caminho de uma máquina."""
    hooks = ajustes.get("hooks", {})
    for evento, grupos in list(hooks.items()):
        restantes = [g for g in grupos
                     if not any(" relay " in h.get("command", "") for h in g.get("hooks", []))]
        if restantes:
            hooks[evento] = restantes
        else:
            del hooks[evento]


def adaptado(nome, texto, args):
    """Troca o que é só da base; devolve None quando o arquivo vai como está."""
    if nome in CONFIGURACOES:
        for chave, valor in (("user_name", args.usuario), ("project_name", args.nome)):
            texto = re.sub(
                rf'(?m)^({chave}\s*[:=]\s*"?)[^"\r\n]*', lambda m: m.group(1) + valor, texto
            )
        return texto
    if nome == "AGENTS.md":
        texto = re.sub(r"(?m)^(- \*\*User\*\*: ).*$", lambda m: m.group(1) + args.usuario, texto)
        return re.sub(r"(?ms)^## Project State\n.*?(?=^## |\Z)", "", texto).rstrip() + "\n"
    if nome == ".claude/settings.json":
        ajustes = json.loads(texto)
        if not args.com_permissoes:
            ajustes.pop("permissions", None)
        sem_loops(ajustes)
        return json.dumps(ajustes, indent=2, ensure_ascii=False) + "\n"
    return None


def completar_gitignore(destino, simular):
    arquivo = destino / ".gitignore"
    atual = arquivo.read_bytes() if arquivo.exists() else b""
    if MARCA.encode("utf-8") in atual:
        return
    separador = b"" if not atual else (b"\n" if atual.endswith(b"\n") else b"\n\n")
    if not simular:
        arquivo.write_bytes(atual + separador + ("\n".join(IGNORAR) + "\n").encode("utf-8"))


def usar_utf8():
    """No Windows, entrada e saída redirecionadas usam cp1252 e quebram nos acentos e setas."""
    for fluxo in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8", errors="replace")


def main():
    usar_utf8()
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("destino", type=Path, help="pasta do projeto que vai receber a base")
    parser.add_argument("--simular", action="store_true", help="só mostra o que faria")
    parser.add_argument("--nome", help="nome do projeto (padrão: nome da pasta)")
    parser.add_argument("--usuario", default="Dev", help="como os agentes chamam você")
    parser.add_argument("--com-permissoes", action="store_true",
                        help="leva a lista de comandos pré-aprovados do Claude Code")
    parser.add_argument("--forcar", action="store_true",
                        help="copia mesmo que o projeto já tenha uma instalação do BMad")
    args = parser.parse_args()

    destino = args.destino.resolve()
    if not destino.is_dir():
        parser.error(f"a pasta não existe: {destino}")
    if destino == BASE or BASE in destino.parents:
        parser.error("o destino é a própria base; informe a pasta do seu projeto")
    # `licencas-da-base/` indica que o `_bmad/` veio daqui, numa adoção anterior
    if (destino / "_bmad").exists() and not (destino / "licencas-da-base").exists() and not args.forcar:
        parser.error("o projeto já usa o BMad; copiar por cima misturaria as instalações. "
                     "Atualize pelo BMad, ou use --forcar se souber o que está fazendo")
    args.nome = re.sub(r"[^\w .-]", "-", args.nome or destino.name)
    args.usuario = re.sub(r"[^\w .-]", "-", args.usuario)
    try:
        nomes = rastreados()
    except (OSError, subprocess.CalledProcessError):
        parser.error("a base precisa ser um clone do Git (use `git clone`, não o download em .zip)")

    copiados, mantidos = 0, []
    for nome in nomes:
        origem, alvo = BASE / nome, destino / no_destino(nome)
        if alvo.exists() or alvo.is_symlink():
            mantidos.append(nome)
            continue
        copiados += 1
        if args.simular:
            continue
        alvo.parent.mkdir(parents=True, exist_ok=True)
        texto = None
        if nome in CONFIGURACOES or nome in ("AGENTS.md", ".claude/settings.json"):
            texto = adaptado(nome, origem.read_text(encoding="utf-8"), args)
        if texto is None:
            shutil.copy2(origem, alvo)
        else:
            alvo.write_bytes(texto.encode("utf-8"))
    completar_gitignore(destino, args.simular)

    print(f"{'Seriam copiados' if args.simular else 'Copiados'}: {copiados} arquivos para {destino}")
    if mantidos:
        print(f"Já existiam e não foram alterados: {len(mantidos)}")
        for nome in mantidos:
            if "/" not in nome or nome == ".claude/settings.json":
                print(f"  - {nome} (compare com o da base e junte o que quiser)")
    claude = destino / "CLAUDE.md"
    if claude.is_file() and "@AGENTS.md" not in claude.read_text(encoding="utf-8", errors="replace"):
        print(
            "\nAtenção: o seu CLAUDE.md não importa o AGENTS.md. Acrescente uma linha\n"
            "com @AGENTS.md para o Claude Code ler as regras da base."
        )
    if not args.simular:
        print(
            "\nPróximos passos, dentro do seu projeto:\n"
            "  1. git status (revise o que entrou antes de fazer o commit)\n"
            "  2. python3 _bmad-output/scripts/project-init-questionnaire.py --essencial\n"
            "  3. Abra o agente: Claude Code (/bmad) ou OpenCode (/bmad-help)"
        )


if __name__ == "__main__":
    sys.exit(main())
