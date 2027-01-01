#!/usr/bin/env python3
"""Questionário de perfil do projeto (novo ou legado), no terminal.

Grava apenas docs/perfil-do-projeto.md. Nunca altera AGENTS.md, CLAUDE.md nem a
configuração do BMAD. As perguntas vêm da skill bmad-project-profile, que faz o
mesmo questionário em conversa com o agente.

Uso:
    python3 project-init-questionnaire.py [--project-root DIR] [opção]

    (sem opção)   pergunta e grava um perfil novo
    --essencial   pergunta só o indispensável; o resto fica pendente
    --atualizar   pergunta só o que está pendente e preserva o restante
    --modelo      grava o perfil sem perguntar, preenchendo o que há de evidência
    --validar     sai com 0 se o perfil está confirmado e sem essencial pendente
    --especialistas
                  mostra os especialistas indicados pelo perfil, sem gravar nada
"""

import argparse
import datetime
import json
import os
import platform
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

PERGUNTAS_REL = Path("skills/bmad-project-profile/references/perguntas.toml")
BASE = Path(__file__).resolve().parents[2]
PERFIL_REL = Path("docs/perfil-do-projeto.md")

# pastas que não são código do projeto
IGNORADAS = {
    ".git", ".agents", ".claude", ".opencode", "_bmad", "_bmad-output", "_waves",
    ".waves", "node_modules", "modules", "vendor", "target", "__pycache__", ".venv",
}
FONTES_PASCAL = {".pas", ".pp", ".dpr", ".dpk", ".lpr", ".inc"}
MARCAS = {
    ".dproj": "Delphi", ".dof": "Delphi", ".dpr": "Delphi", ".lpi": "Lazarus/FPC",
    ".lpr": "Lazarus/FPC", ".java": "Java", ".py": "Python", ".php": "PHP",
    ".cs": "C#", ".ts": "TypeScript",
}
MAX_ARQUIVOS = 20000
MAX_BYTES = 512 * 1024

LINHA = re.compile(r"^- `(?P<id>[A-Z]\d{2})` \*\*(?P<texto>.*?)\*\* → (?P<resto>.*)$")
PENDENTE = "_pendente_"
TITULO_ESPECIALISTAS = "## Especialistas e próximos passos"


def carregar():
    """Perguntas e regras de indicação declaradas pela skill bmad-project-profile."""
    for raiz in (".claude", ".agents"):
        caminho = BASE / raiz / PERGUNTAS_REL
        if caminho.is_file():
            with caminho.open("rb") as arquivo:
                dados = tomllib.load(arquivo)
            return dados["pergunta"], dados
    sys.exit(f"não encontrei {PERGUNTAS_REL} em {BASE}")


def ajustar_ao_perfil_instalado(perguntas, raiz):
    """Quem instalou só o OpenCode não deve receber o Claude Code como sugestão."""
    try:
        registro = raiz / "licencas-da-base" / "instalacao.json"
        agente = json.loads(registro.read_text(encoding="utf-8")).get("agente")
    except (OSError, ValueError, AttributeError):
        return
    if agente == "opencode":
        for pergunta in perguntas:
            if pergunta["id"] == "C01":
                pergunta["padrao"] = "OpenCode"


# ── evidências ──────────────────────────────────────────────────────────────

def listar_arquivos(raiz):
    total = 0
    for pasta, subpastas, nomes in os.walk(raiz):
        subpastas[:] = sorted(s for s in subpastas if s not in IGNORADAS)
        for nome in sorted(nomes):
            caminho = Path(pasta) / nome
            if caminho.is_symlink():
                continue
            yield caminho
            total += 1
            if total >= MAX_ARQUIVOS:
                return


def analisar_pascal(caminho):
    with caminho.open("rb") as arquivo:
        dados = arquivo.read(MAX_BYTES)
    if dados.startswith(b"\xef\xbb\xbf"):
        codificacao = "UTF-8 com BOM"
    elif dados.isascii():
        codificacao = "ASCII"
    else:
        try:
            dados.decode("utf-8")
            codificacao = "UTF-8 sem BOM"
        except UnicodeDecodeError:
            codificacao = "ANSI (não é UTF-8)"
    fim = "CRLF" if b"\r\n" in dados else "LF"
    recuos = [len(m) for m in re.findall(rb"(?m)^( +)[^ \r\n]", dados)]
    tabs = len(re.findall(rb"(?m)^\t", dados))
    if tabs > len(recuos):
        recuo = "tabulação"
    elif recuos:
        recuo = f"{min(recuos)} espaços"
    else:
        recuo = None
    return codificacao, fim, recuo


def mais_comuns(contagem):
    return ", ".join(nome for nome, _ in contagem.most_common(3))


def coletar_evidencias(raiz):
    stack, codificacoes, fins, recuos = Counter(), Counter(), Counter(), Counter()
    sufixos = set()
    onde = set()
    horse = angular = False
    for caminho in listar_arquivos(raiz):
        sufixo = caminho.suffix.lower()
        sufixos.add(sufixo)
        if sufixo in MARCAS or sufixo in FONTES_PASCAL:
            partes = caminho.relative_to(raiz).parts
            onde.add(partes[0] + "/" if len(partes) > 1 else "raiz")
        if sufixo in MARCAS:
            stack[MARCAS[sufixo]] += 1
        elif sufixo in {".pas", ".pp"}:
            stack["Object Pascal"] += 1
        if caminho.name.lower() == "angular.json":
            stack["Angular"] += 1
            angular = True
        if caminho.name.lower() == "boss.json":
            horse = horse or b"horse" in caminho.read_bytes()[:MAX_BYTES].lower()
        if sufixo in FONTES_PASCAL:
            codificacao, fim, recuo = analisar_pascal(caminho)
            codificacoes[codificacao] += 1
            fins[fim] += 1
            if recuo:
                recuos[recuo] += 1
    evidencias = {}
    terminal = {"Linux": "Linux", "Windows": "Windows", "Darwin": "macOS"}.get(platform.system())
    if terminal:
        evidencias["so"] = terminal
    if stack:
        nomes = [nome for nome, _ in stack.most_common()]
        if horse:
            nomes.append("Horse")
        evidencias["tipo"] = "legado"
        evidencias["stack"] = ", ".join(nomes)
        evidencias["onde"] = ", ".join(sorted(onde)[:5])
    lazarus = bool(sufixos & {".lpi", ".lpr"})
    delphi = bool(sufixos & {".dproj", ".dof", ".dpr"})
    if lazarus and delphi:
        evidencias["ide"] = "Lazarus e Delphi (ambos no código)"
    elif lazarus:
        evidencias["ide"] = "Lazarus (FPC)"
    elif delphi:
        evidencias["ide"] = "Delphi"
    entregas = [
        nome for nome, achou in (
            ("aplicação desktop", bool(sufixos & {".lfm", ".dfm", ".fmx"})),
            ("API ou microsserviço", horse),
            ("aplicação web", angular),
        ) if achou
    ]
    if entregas:
        evidencias["entregas"] = ", ".join(entregas)
    if recuos:
        predominante = recuos.most_common(1)[0][0]
        evidencias["indentacao"] = f"predominante no código atual: {predominante}; código novo: 3 espaços"
    if codificacoes:
        evidencias["codificacao"] = f"{mais_comuns(codificacoes)}; {mais_comuns(fins)}"
    return evidencias


# ── regras ──────────────────────────────────────────────────────────────────

def usa_pascal(respostas):
    return bool(re.search(r"delphi|pascal|lazarus|fpc", respostas.get("T01", ""), re.I))


def condicoes_atendidas(item, respostas):
    """"se": ao menos um par casa. "e": todos os pares casam."""
    def casa(par):
        return re.search(par[1], respostas.get(par[0], ""), re.I)

    alguma = item.get("se")
    return (not alguma or any(map(casa, alguma.items()))) and all(map(casa, item.get("e", {}).items()))


def aplicavel(pergunta, respostas):
    quando = pergunta.get("quando")
    if quando and respostas.get("P01", "novo") != quando:
        return False
    if pergunta.get("pascal") and not usa_pascal(respostas):
        return False
    return condicoes_atendidas(pergunta, respostas)


def normalizar(pergunta, texto):
    """Converte a escolha de uma pergunta com opções; None se inválida."""
    opcoes = pergunta.get("opcoes")
    if not opcoes:
        return texto
    multipla = pergunta.get("multipla", False)
    if multipla and re.fullmatch(r"[\d ,;]+", texto):
        partes = re.findall(r"\d+", texto)
    else:
        partes = [p.strip() for p in re.split(r"[,;]" if multipla else r"$", texto) if p.strip()]
    nomes = {o.lower(): o for o in opcoes}
    escolhidas = []
    for parte in partes:
        if parte.isdigit() and 1 <= int(parte) <= len(opcoes):
            nome = opcoes[int(parte) - 1]
        else:
            nome = nomes.get(parte.lower())
        if nome is None:
            return None
        if nome not in escolhidas:
            escolhidas.append(nome)
    return ", ".join(escolhidas) or None


def sugerir(pergunta, respostas):
    if pergunta.get("padrao_delphi"):
        linguagens = respostas.get("T01", "")
        if re.search("delphi", linguagens, re.I) and not re.search("lazarus|fpc|free pascal", linguagens, re.I):
            return pergunta["padrao_delphi"]
    return pergunta.get("padrao")


def perguntar(pergunta, evidencia, padrao):
    """Retorna (resposta, origem); (None, None) deixa pendente. Lança EOFError."""
    print(f"\n[{pergunta['id']}] {pergunta['texto']}")
    if pergunta.get("opcoes"):
        print("   " + "\n   ".join(f"{i}) {o}" for i, o in enumerate(pergunta["opcoes"], 1)))
        if pergunta.get("multipla"):
            print("   Pode escolher várias, separadas por vírgula (ex.: 1,2).")
    if evidencia or padrao:
        print(f"   Enter aceita: {evidencia or padrao}")
    while True:
        texto = " ".join(input("   > ").split())
        if texto == "?":
            print(f"   Por quê: {pergunta['porque']}")
            continue
        if not texto:
            if evidencia:
                return evidencia, "evidência"
            return (padrao, "padrão") if padrao else (None, None)
        valor = normalizar(pergunta, texto)
        if valor is None:
            print("   Escolha uma das opções.")
            continue
        return valor, "usuário"


# ── registro ────────────────────────────────────────────────────────────────

def linha_de(pergunta, resposta, origem):
    valor = f"{resposta} _({origem})_" if resposta else PENDENTE
    return f"- `{pergunta['id']}` **{pergunta['texto']}** → {valor}"


def indicado(especialista, respostas):
    if especialista.get("pascal") and not usa_pascal(respostas):
        return False
    quando = especialista.get("quando")
    if quando and respostas.get("P01", "novo") != quando:
        return False
    return condicoes_atendidas(especialista, respostas)


def roteiro(respostas, com_loop):
    """Passos na versão do BMad do agente principal: 7 no Claude Code, 6 nos demais."""
    legado = respostas.get("P01") == "legado"
    claude = "claude" in (respostas.get("C01") or "Claude Code").lower()
    # sem a IDE respondida vale a mesma sugestão de T02 (Delphi quando só se fala em Delphi)
    ide = respostas.get("T02") or sugerir({"padrao": "Lazarus", "padrao_delphi": "Delphi"}, respostas)
    lazarus = usa_pascal(respostas) and "lazarus" in ide.lower()
    compilar = "compilar com `lazbuild`" if lazarus else "compilar o projeto"
    tem_telas = re.search("desktop|web|móvel", respostas.get("T04", ""))
    construir = "/bmad-agent-dev" if claude else "/bmad-build"
    if legado:
        passos = [
            "`/bmad-project-context`: registrar stack e convenções do código existente",
            f"Diagnóstico com o especialista de tecnologia e {compilar} antes de mudar qualquer coisa",
            "`/bmad-code-review`: linha de base de qualidade",
            f"`{construir}`: mudanças pequenas, uma por vez, com verificação",
        ]
    else:
        if claude:
            passos = ["`/bmad`: configurar e confirmar o caminho",
                      "`/bmad-agent-pm` e `/bmad-agent-architect`: requisitos e decisões"]
            telas, dividir = "/bmad-agent-ux-designer", "`/bmad-agent-po`: iniciativa, épicos e tickets"
        else:
            passos = ["`/bmad-help`: confirmar o caminho",
                      "`/bmad-create-prd` e `/bmad-architecture`: requisitos e decisões"]
            telas = "/bmad-ux"
            dividir = "`/bmad-create-epics-and-stories` e `/bmad-sprint-planning`: dividir e acompanhar o trabalho"
        if tem_telas:
            passos.append(f"`{telas}`: telas e fluxos")
        passos += [
            dividir,
            f"`{construir}` com o especialista de tecnologia; {compilar} e testar a cada entrega",
            "`/bmad-code-review`: revisar antes de integrar",
        ]
    if com_loop:
        if legado:
            passos.append("`/bmad-agent-po`: o loop precisa de uma iniciativa com tickets")
        passos.append("Antes de rodar sem supervisão: preencha `[verify] commands`, "
                      "`bmad-loop validate` e `bmad-loop run --dry-run`")
    terminais = respostas.get("T10", "")
    diagnosticos = [
        f"`{comando}`" for nome, comando in (
            ("Linux", "bash _bmad-output/scripts/diagnostico-linux.sh"),
            ("Windows", "powershell -NoProfile -ExecutionPolicy Bypass -File _bmad-output\\scripts\\diagnostico-windows.ps1"),
        ) if nome in terminais
    ]
    if diagnosticos:
        passos.insert(0, "Reconhecer o terminal (somente leitura): " + " ou ".join(diagnosticos))
    return [f"{i}. {passo}" for i, passo in enumerate(passos, 1)]


def orquestracao(dados, respostas):
    """Tabela de orquestradores e avisos; informa se o loop foi indicado."""
    escolhidos = [o for o in dados["orquestrador"] if condicoes_atendidas(o, respostas)]
    linhas = ["### Orquestração", "", "| Orquestrador | Usar para | Indicado porque |", "|---|---|---|"]
    linhas += [f"| {o['nome']} | {o['usar_para']} | {o['motivo']} |" for o in escolhidos]
    linhas.append("")
    for aviso in dados["aviso"]:
        if condicoes_atendidas(aviso, respostas):
            linhas += [f"> ⚠️ {aviso['texto']}", ""]
    return linhas, any("bmad-loop" in o["nome"] for o in escolhidos)


def especialistas(dados, respostas):
    """Seção do perfil com quem usar, para quê, por quê e em que ordem."""
    linhas = [TITULO_ESPECIALISTAS, ""]
    faltam = [i for i in ("T01", "T04") if not respostas.get(i)]
    if faltam:
        linhas += [f"Indicação provisória: responda {' e '.join(faltam)}.", ""]
    for tipo, titulo, vazio in (
        ("tecnologia", "Especialistas de tecnologia", "Nenhum especialista de tecnologia cobre esta stack."),
        ("apoio", "Apoio no ciclo", "Nenhum."),
        ("operacao", "Suporte operacional", "Nenhum: informe a plataforma (T03) ou o terminal (T10)."),
    ):
        linhas += [f"### {titulo}", ""]
        escolhidos = [e for e in dados["especialista"] if e["tipo"] == tipo and indicado(e, respostas)]
        if escolhidos:
            linhas += ["| Especialista | Usar para | Indicado porque |", "|---|---|---|"]
            linhas += [f"| `{e['nome']}` | {e['usar_para']} | {e['motivo']} |" for e in escolhidos]
        else:
            linhas.append(vazio)
        linhas.append("")
    tabela, com_loop = orquestracao(dados, respostas)
    return linhas + tabela + ["### Roteiro", ""] + roteiro(respostas, com_loop)


def situacao(perguntas, respostas, confirmado):
    faltam = [
        p["id"] for p in perguntas
        if p.get("essencial") and aplicavel(p, respostas) and not respostas.get(p["id"])
    ]
    return "confirmado" if confirmado and not faltam else "pendente"


def documento(perguntas, dados, respostas, origens, confirmado):
    linhas = [
        "# Perfil do projeto",
        "",
        "Referência para agentes e pessoas: leia antes de qualquer tarefa. Edite à vontade,",
        "mantendo o formato das linhas. Não registre segredo nem dado pessoal aqui.",
        "",
        f"- **Situação:** {situacao(perguntas, respostas, confirmado)}",
        f"- **Atualizado em:** {datetime.date.today().isoformat()}",
    ]
    secao = None
    for p in perguntas:
        if not aplicavel(p, respostas):
            continue
        if p["secao"] != secao:
            secao = p["secao"]
            linhas += ["", f"## {secao}", ""]
        linhas.append(linha_de(p, respostas.get(p["id"]), origens.get(p["id"])))
    linhas += [""] + especialistas(dados, respostas)
    return "\n".join(linhas) + "\n"


def ler_perfil(texto):
    """Respostas preenchidas e posição de cada linha de pergunta."""
    respostas, posicoes = {}, {}
    for numero, linha in enumerate(texto.split("\n")):
        achado = LINHA.match(linha)
        if not achado:
            continue
        posicoes[achado["id"]] = numero
        resto = achado["resto"].strip()
        if resto != PENDENTE:
            respostas[achado["id"]] = re.sub(r"\s*_\((usuário|evidência|padrão)\)_$", "", resto)
    return respostas, posicoes


def gravar(caminho, texto):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    temporario = caminho.with_suffix(".md.tmp")
    temporario.write_text(texto, encoding="utf-8", newline="\n")
    temporario.replace(caminho)


# ── modos ───────────────────────────────────────────────────────────────────

def coletar(perguntas, evidencias, respostas, origens, filtro):
    """Pergunta, na ordem, o que passar no filtro. Retorna False se a entrada acabou."""
    for p in perguntas:
        if p["id"] in respostas or not aplicavel(p, respostas) or not filtro(p):
            continue
        try:
            if p.get("evidencia") == "tipo" and evidencias.get("onde"):
                print(f"\n(código encontrado em: {evidencias['onde']})")
            resposta, origem = perguntar(p, evidencias.get(p.get("evidencia")), sugerir(p, respostas))
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada encerrada: o restante fica pendente.")
            return False
        if resposta:
            respostas[p["id"]], origens[p["id"]] = resposta, origem
    return True


def mostrar_resumo(perguntas, dados, respostas):
    print("\nResumo:")
    for p in perguntas:
        if respostas.get(p["id"]) and aplicavel(p, respostas):
            print(f"  {p['id']} {p['texto']} {respostas[p['id']]}")
    print()
    print("\n".join(especialistas(dados, respostas)))


def confirmar():
    try:
        return input("\nAs respostas estão corretas? (s/N) ").strip().lower() in ("s", "sim")
    except (EOFError, KeyboardInterrupt):
        return False


def novo(raiz, perguntas, dados, args):
    evidencias = coletar_evidencias(raiz)
    respostas, origens = {}, {}
    confirmado = False
    if args.modelo:
        for p in perguntas:
            valor = evidencias.get(p.get("evidencia"))
            if valor:
                respostas[p["id"]], origens[p["id"]] = valor, "evidência"
    else:
        print("Perfil do projeto. '?' explica a pergunta; Enter pula ou aceita a sugestão.")
        filtro = (lambda p: p.get("essencial")) if args.essencial else (lambda p: True)
        if coletar(perguntas, evidencias, respostas, origens, filtro):
            # o que não foi perguntado e tem padrão entra no perfil e no resumo
            for p in perguntas:
                padrao = sugerir(p, respostas)
                if args.essencial and padrao and aplicavel(p, respostas) and p["id"] not in respostas:
                    respostas[p["id"]], origens[p["id"]] = padrao, "padrão"
            mostrar_resumo(perguntas, dados, respostas)
            confirmado = confirmar()
    return documento(perguntas, dados, respostas, origens, confirmado)


def atualizar(perguntas, dados, texto, evidencias):
    respostas, posicoes = ler_perfil(texto)
    anteriores = set(respostas)
    origens = {}
    coletar(perguntas, evidencias, respostas, origens, lambda p: True)
    linhas = texto.split("\n")
    novas = []
    for p in perguntas:
        ident = p["id"]
        if ident in anteriores or not aplicavel(p, respostas):
            continue
        if ident in posicoes:
            if respostas.get(ident):
                linhas[posicoes[ident]] = linha_de(p, respostas[ident], origens[ident])
        else:
            novas.append(linha_de(p, respostas.get(ident), origens.get(ident)))
    if TITULO_ESPECIALISTAS in linhas:
        inicio = linhas.index(TITULO_ESPECIALISTAS)
        fim = next(
            (i for i in range(inicio + 1, len(linhas)) if linhas[i].startswith("## ")),
            len(linhas),
        )
        linhas[inicio:fim] = especialistas(dados, respostas) + [""]
    if novas:
        linhas += ["", "## Perguntas acrescentadas", ""] + novas
    completo = situacao(perguntas, respostas, True) == "confirmado"
    confirmado = confirmar() if completo else False
    for i, linha in enumerate(linhas):
        if linha.startswith("- **Situação:**"):
            linhas[i] = f"- **Situação:** {situacao(perguntas, respostas, confirmado)}"
        elif linha.startswith("- **Atualizado em:**"):
            linhas[i] = f"- **Atualizado em:** {datetime.date.today().isoformat()}"
    return "\n".join(linhas).rstrip("\n") + "\n"


def ler_texto(caminho):
    try:
        return caminho.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        print(f"o perfil não está em UTF-8: {caminho}\nsalve o arquivo como UTF-8 e rode de novo", file=sys.stderr)
        sys.exit(2)


def validar(perguntas, caminho):
    if not caminho.is_file():
        print(f"perfil ausente: {caminho}")
        return 1
    texto = ler_texto(caminho)
    respostas, _ = ler_perfil(texto)
    faltam = [
        p["id"] for p in perguntas
        if p.get("essencial") and aplicavel(p, respostas) and p["id"] not in respostas
    ]
    confirmado = "- **Situação:** confirmado" in texto.split("\n")
    if faltam:
        print("essenciais pendentes: " + ", ".join(faltam))
    if not confirmado:
        print("perfil ainda não confirmado")
    if faltam or not confirmado:
        return 1
    print("perfil confirmado")
    return 0


def usar_utf8():
    """No Windows, entrada e saída redirecionadas usam cp1252 e quebram nos acentos e setas."""
    for fluxo in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8", errors="replace")


def main():
    usar_utf8()
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    modo = parser.add_mutually_exclusive_group()
    for nome in ("essencial", "atualizar", "modelo", "validar", "especialistas"):
        modo.add_argument(f"--{nome}", action="store_true")
    args = parser.parse_args()

    raiz = args.project_root.resolve()
    if not raiz.is_dir():
        print(f"diretório não existe: {raiz}", file=sys.stderr)
        return 2
    perguntas, dados = carregar()
    ajustar_ao_perfil_instalado(perguntas, raiz)
    caminho = raiz / PERFIL_REL

    if args.validar:
        return validar(perguntas, caminho)
    if args.especialistas:
        if not caminho.is_file():
            print(f"perfil ausente: {caminho}", file=sys.stderr)
            return 1
        respostas, _ = ler_perfil(ler_texto(caminho))
        print("\n".join(especialistas(dados, respostas)))
        return 0
    if args.atualizar:
        if not caminho.is_file():
            print(f"não há perfil para atualizar: {caminho}", file=sys.stderr)
            return 2
        texto = ler_texto(caminho)
        gravar(caminho, atualizar(perguntas, dados, texto, coletar_evidencias(raiz)))
    else:
        if caminho.exists():
            print(f"o perfil já existe: {caminho}\nuse --atualizar para completá-lo", file=sys.stderr)
            return 2
        gravar(caminho, novo(raiz, perguntas, dados, args))
    print(f"\nperfil gravado em {caminho}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
