"""Testes do questionário de perfil do projeto.

Rodar: python3 -m unittest discover -s _bmad-output/scripts/tests
"""

import platform
import re
import os
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "_bmad-output" / "scripts" / "project-init-questionnaire.py"
PERGUNTAS = ROOT / ".claude" / "skills" / "bmad-project-profile" / "references" / "perguntas.toml"


def perguntas():
    return tomllib.loads(PERGUNTAS.read_text(encoding="utf-8"))["pergunta"]


def valor_valido(pergunta):
    return "1" if pergunta.get("opcoes") else "resposta"


class Base(unittest.TestCase):
    def setUp(self):
        temporario = tempfile.TemporaryDirectory()
        self.addCleanup(temporario.cleanup)
        self.dir = Path(temporario.name)

    def rodar(self, *args, entrada=""):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--project-root", str(self.dir), *args],
            input=entrada, capture_output=True, text=True, encoding="utf-8", timeout=60,
        )

    def perfil(self):
        return (self.dir / "docs" / "perfil-do-projeto.md").read_text(encoding="utf-8")

    def linha(self, ident):
        achadas = [l for l in self.perfil().splitlines() if l.startswith(f"- `{ident}` ")]
        self.assertEqual(len(achadas), 1, f"linha de {ident}: {achadas}")
        return achadas[0]

    def arquivos(self):
        return sorted(p.relative_to(self.dir).as_posix() for p in self.dir.rglob("*") if p.is_file())

    def responder(self, respostas, confirmar="s"):
        """Gera a entrada na ordem do arquivo de perguntas, pulando as não aplicáveis."""
        tipo = respostas.get("P01", "novo")
        pascal = any(n in respostas.get("T01", "").lower() for n in ("delphi", "pascal", "lazarus", "fpc"))
        opcoes = {p["id"]: p.get("opcoes", []) for p in perguntas()}

        def nomes(ident):
            """Resposta com os números das opções trocados pelos nomes."""
            texto = respostas.get(ident, "")
            return ", ".join(
                opcoes[ident][int(x) - 1] if x.isdigit() and opcoes[ident] else x for x in texto.split(",")
            )

        linhas = []
        for p in perguntas():
            if p.get("quando") not in (None, tipo):
                continue
            if p.get("pascal") and not pascal:
                continue
            condicoes = p.get("se")
            if condicoes and not any(re.search(v, nomes(k), re.I) for k, v in condicoes.items()):
                continue
            linhas.append(respostas.get(p["id"], ""))
        linhas.append(confirmar)
        return "\n".join(linhas) + "\n"

    def essenciais(self, **extra):
        respostas = {p["id"]: valor_valido(p) for p in perguntas() if p.get("essencial")}
        respostas["P01"] = "novo"
        respostas.update(extra)
        return respostas


class ArquivoDePerguntas(unittest.TestCase):
    def test_ids_unicos_e_campos_obrigatorios(self):
        todas = perguntas()
        ids = [p["id"] for p in todas]
        self.assertEqual(len(ids), len(set(ids)))
        for p in todas:
            for campo in ("id", "secao", "texto", "porque"):
                self.assertTrue(p.get(campo), f"{p.get('id')}: falta {campo}")
        self.assertEqual(ids[0], "P01")


class SemSobrescrever(Base):
    def test_modelo_cria_apenas_o_perfil(self):
        for nome in ("AGENTS.md", "CLAUDE.md"):
            (self.dir / nome).write_text("instruções do projeto\n", encoding="utf-8")
        r = self.rodar("--modelo")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.arquivos(), ["AGENTS.md", "CLAUDE.md", "docs/perfil-do-projeto.md"])
        self.assertEqual((self.dir / "AGENTS.md").read_text(encoding="utf-8"), "instruções do projeto\n")
        self.assertIn("**Situação:** pendente", self.perfil())
        self.assertIn("_pendente_", self.linha("P03"))

    def test_nao_sobrescreve_perfil_existente(self):
        (self.dir / "docs").mkdir()
        (self.dir / "docs" / "perfil-do-projeto.md").write_text("meu perfil\n", encoding="utf-8")
        r = self.rodar("--modelo")
        self.assertEqual(r.returncode, 2)
        self.assertIn("--atualizar", r.stderr)
        self.assertEqual(self.perfil(), "meu perfil\n")


class Evidencias(Base):
    def test_legado_delphi_preenche_pelo_que_encontra(self):
        (self.dir / "App.dproj").write_text("<Project/>", encoding="utf-8")
        fonte = "unit U;\r\ninterface\r\nimplementation\r\nprocedure A;\r\nbegin\r\n  // ação\r\nend;\r\nend.\r\n"
        (self.dir / "U.pas").write_bytes(fonte.encode("cp1252"))
        r = self.rodar("--modelo")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("legado _(evidência)_", self.linha("P01"))
        self.assertIn("Delphi", self.linha("T01"))
        self.assertIn("2 espaços", self.linha("Q01"))
        self.assertIn("ANSI", self.linha("Q02"))
        self.assertIn("CRLF", self.linha("Q02"))
        self.assertIn("bmad-agent-delphi", self.perfil())
        self.linha("L01")

    def test_ignora_as_pastas_da_propria_base(self):
        for pasta in ("_bmad-output", ".claude"):
            (self.dir / pasta).mkdir()
            (self.dir / pasta / "x.pas").write_text("unit x;", encoding="utf-8")
        self.rodar("--modelo")
        self.assertIn("_pendente_", self.linha("T01"))


class Interativo(Base):
    def test_projeto_novo_pascal_usa_padrao_de_3_espacos(self):
        r = self.rodar(entrada=self.responder(self.essenciais(T01="Delphi 13")))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("3 espaços _(padrão)_", self.linha("Q01"))
        self.assertIn("Delphi 13 _(usuário)_", self.linha("T01"))
        self.assertIn("**Situação:** confirmado", self.perfil())
        self.assertNotIn("`L01`", self.perfil())

    def test_sem_pascal_nao_pergunta_o_que_e_so_de_pascal(self):
        r = self.rodar(entrada=self.responder(self.essenciais(T01="Java 21")))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("`Q01`", self.perfil())
        self.assertIn("bmad-agent-java21", self.perfil())
        self.assertNotIn("bmad-agent-delphi", self.perfil())

    def test_fim_da_entrada_salva_o_restante_como_pendente(self):
        r = self.rodar(entrada="novo\nMeu Sistema\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Meu Sistema _(usuário)_", self.linha("P02"))
        self.assertIn("_pendente_", self.linha("P03"))
        self.assertIn("**Situação:** pendente", self.perfil())

    def test_essencial_pergunta_so_o_indispensavel(self):
        feitas = [
            p for p in perguntas()
            if p.get("essencial") and p.get("quando") != "legado" and not p.get("pascal")
        ]
        entrada = "\n".join("novo" if p["id"] == "P01" else valor_valido(p) for p in feitas) + "\ns\n"
        r = self.rodar("--essencial", entrada=entrada)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("**Situação:** confirmado", self.perfil())
        self.assertIn("_pendente_", self.linha("P02"))


class AtualizarEValidar(Base):
    def test_atualizar_so_pergunta_o_que_falta_e_preserva_anotacoes(self):
        self.rodar(entrada="novo\nMeu Sistema\n")
        arquivo = self.dir / "docs" / "perfil-do-projeto.md"
        arquivo.write_text(self.perfil() + "\n## Anotações\n\nNão apagar.\n", encoding="utf-8")
        r = self.rodar("--atualizar", entrada="controlar estoque\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Meu Sistema _(usuário)_", self.linha("P02"))
        self.assertIn("controlar estoque _(usuário)_", self.linha("P03"))
        self.assertIn("Não apagar.", self.perfil())

    def test_validar(self):
        self.assertEqual(self.rodar("--validar").returncode, 1)
        self.rodar("--modelo")
        r = self.rodar("--validar")
        self.assertEqual(r.returncode, 1)
        self.assertIn("P03", r.stdout)
        (self.dir / "docs" / "perfil-do-projeto.md").unlink()
        self.rodar(entrada=self.responder(self.essenciais(T01="Delphi 7")))
        r = self.rodar("--validar")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_atualizar_recalcula_os_especialistas(self):
        respostas = {q["id"]: valor_valido(q) for q in perguntas()}
        respostas.update(P01="novo", T01="Object Pascal", T04="")
        self.rodar(entrada=self.responder(respostas))
        self.assertNotIn("bmad-agent-pascal-services", self.perfil())
        r = self.rodar("--atualizar", entrada="2\ns\n")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("API ou microsserviço _(usuário)_", self.linha("T04"))
        self.assertIn("bmad-agent-pascal-services", self.perfil())
        self.assertEqual(self.perfil().count("## Especialistas e próximos passos"), 1)


class Especialistas(Base):
    def indicar(self, **respostas):
        r = self.rodar(entrada=self.responder(self.essenciais(**respostas)))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        texto = self.perfil()
        return texto[texto.index("## Especialistas e próximos passos"):]

    def test_todo_especialista_declarado_existe_nas_duas_arvores(self):
        declarados = tomllib.loads(PERGUNTAS.read_text(encoding="utf-8"))["especialista"]
        self.assertGreater(len(declarados), 5)
        for especialista in declarados:
            for arvore in (".claude", ".agents"):
                skill = ROOT / arvore / "skills" / especialista["nome"] / "SKILL.md"
                self.assertTrue(skill.is_file(), f"{arvore}: {especialista['nome']}")

    def test_object_pascal_usa_lazarus_como_base(self):
        indicacao = self.indicar(T01="Object Pascal", T02="", T04="2")
        self.assertIn("Lazarus (FPC) _(padrão)_", self.linha("T02"))
        self.assertIn("bmad-agent-objectpascal", indicacao)
        self.assertIn("bmad-agent-pascal-services", indicacao)
        self.assertNotIn("bmad-agent-delphi", indicacao)
        self.assertIn("lazbuild", indicacao)

    def test_projeto_delphi_sugere_delphi(self):
        indicacao = self.indicar(T01="Delphi 13", T02="")
        self.assertIn("Delphi _(padrão)_", self.linha("T02"))
        self.assertIn("bmad-agent-delphi", indicacao)
        self.assertNotIn("lazbuild", indicacao)

    def test_escolha_multipla_por_numero(self):
        indicacao = self.indicar(T01="Object Pascal", T04="1,2")
        self.assertIn("aplicação desktop, API ou microsserviço _(usuário)_", self.linha("T04"))
        self.assertIn("bmad-agent-ux-designer", indicacao)
        self.assertIn("bmad-agent-pascal-services", indicacao)

    def test_escolha_invalida_repete_a_pergunta(self):
        self.indicar(T01="Object Pascal", T04="99\n1")
        self.assertIn("aplicação desktop _(usuário)_", self.linha("T04"))

    def test_texto_livre_nao_indica_especialista_por_engano(self):
        indicacao = self.indicar(T01="Object Pascal", T04="1", T07="não há API REST nem serviço")
        self.assertNotIn("bmad-agent-pascal-services", indicacao)

    def test_web_indica_impeccable_e_angular(self):
        indicacao = self.indicar(T01="Java 21, Angular 21", T04="5")
        for nome in ("impeccable", "bmad-agent-angular21", "bmad-agent-java21"):
            self.assertIn(nome, indicacao)
        self.assertNotIn("bmad-agent-objectpascal", indicacao)

    def test_stack_sem_especialista_de_tecnologia(self):
        indicacao = self.indicar(T01="Python 3", T04="8")
        self.assertIn("Nenhum especialista de tecnologia", indicacao)
        self.assertIn("bmad-agent-dev", indicacao)

    def test_legado_lazarus_por_evidencia(self):
        (self.dir / "app.lpi").write_text("<CONFIG/>", encoding="utf-8")
        (self.dir / "main.lfm").write_text("object F: TForm\nend\n", encoding="utf-8")
        (self.dir / "main.pas").write_text("unit main;\n", encoding="utf-8")
        self.rodar("--modelo")
        self.assertIn("Lazarus (FPC) _(evidência)_", self.linha("T02"))
        self.assertIn("aplicação desktop _(evidência)_", self.linha("T04"))
        self.assertIn("/bmad-project-context", self.perfil())
        self.assertNotIn("bmad-agent-delphi", self.perfil())

    def test_terminal_atual_vem_preenchido_e_indica_o_especialista(self):
        nome = {"Linux": "Linux", "Windows": "Windows", "Darwin": "macOS"}[platform.system()]
        self.rodar("--modelo")
        self.assertIn(f"{nome} _(evidência)_", self.linha("T10"))
        if nome != "macOS":
            self.assertIn(f"bmad-agent-{nome.lower()}", self.perfil())

    def test_plataforma_alvo_e_terminal_indicam_os_dois_sistemas(self):
        indicacao = self.indicar(T01="Delphi 13", T03="Windows Server", T10="2")
        self.assertIn("### Suporte operacional", indicacao)
        self.assertIn("bmad-agent-windows", indicacao)
        self.assertIn("bmad-agent-linux", indicacao)

    def test_so_linux_nao_indica_windows(self):
        indicacao = self.indicar(T01="Python 3", T03="Ubuntu 26.04", T10="2")
        self.assertIn("bmad-agent-linux", indicacao)
        self.assertNotIn("bmad-agent-windows", indicacao)

    def test_especialistas_recalcula_a_partir_do_perfil_editado(self):
        self.assertEqual(self.rodar("--especialistas").returncode, 1)
        self.rodar("--modelo")
        arquivo = self.dir / "docs" / "perfil-do-projeto.md"
        linhas = self.perfil().split("\n")
        for i, linha in enumerate(linhas):
            if linha.startswith("- `T01` "):
                linhas[i] = linha.replace("_pendente_", "Delphi 7")
        arquivo.write_text("\n".join(linhas), encoding="utf-8")
        antes = self.perfil()
        r = self.rodar("--especialistas")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("bmad-agent-delphi", r.stdout)
        self.assertEqual(self.perfil(), antes)


class Usabilidade(Base):
    def test_essencial_mostra_resumo_e_preenche_os_padroes(self):
        feitas = [p for p in perguntas() if p.get("essencial") and p.get("quando") != "legado"]
        respostas = {"P01": "novo", "T01": "Object Pascal", "T02": "", "T04": "2"}
        entrada = "\n".join(respostas.get(p["id"], valor_valido(p)) for p in feitas) + "\ns\n"
        r = self.rodar("--essencial", entrada=entrada)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("3 espaços _(padrão)_", self.linha("Q01"))
        resumo = r.stdout[r.stdout.index("Resumo"):]
        self.assertIn("3 espaços", resumo)
        self.assertIn("bmad-agent-pascal-services", resumo)

    def test_diz_onde_achou_o_codigo(self):
        (self.dir / "app").mkdir()
        (self.dir / "app" / "x.py").write_text("x = 1\n", encoding="utf-8")
        r = self.rodar(entrada="\n")
        self.assertIn("código encontrado em: app/", r.stdout)

    def test_perfil_fora_de_utf8_explica_em_vez_de_quebrar(self):
        (self.dir / "docs").mkdir()
        (self.dir / "docs" / "perfil-do-projeto.md").write_bytes("# Situação\n".encode("cp1252"))
        r = self.rodar("--validar")
        self.assertEqual(r.returncode, 2)
        self.assertIn("UTF-8", r.stderr)
        self.assertNotIn("Traceback", r.stderr)


class Orquestracao(Base):
    def test_instalacao_so_opencode_sugere_o_opencode(self):
        registro = self.dir / "licencas-da-base" / "instalacao.json"
        registro.parent.mkdir()
        registro.write_text('{"agente": "opencode", "extras": true}', encoding="utf-8")
        self.perfil_com()
        self.assertIn("→ OpenCode _(padrão)_", self.linha("C01"))

    def test_saida_redirecionada_no_windows_sai_em_utf8(self):
        """No Windows, saída redirecionada usa cp1252 se o script não escolher a codificação."""
        entrada = self.responder(self.essenciais(C01="1,2", C02="2", C03="1"))
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--project-root", str(self.dir)],
            input=entrada.encode("utf-8"), capture_output=True, timeout=60,
            env={**os.environ, "PYTHONIOENCODING": "cp1252"},
        )
        self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", "replace"))
        self.assertIn("respostas", r.stdout.decode("utf-8"))

    def perfil_com(self, **respostas):
        saida = self.rodar(entrada=self.responder(self.essenciais(**respostas)))
        self.assertEqual(saida.returncode, 0, saida.stderr)
        return self.perfil()

    def secao(self, texto):
        self.assertIn("### Orquestração", texto)
        return texto.split("### Orquestração")[1].split("### Roteiro")[0]

    def roteiro(self, texto):
        return texto.split("### Roteiro")[1]

    def tabela(self, texto):
        return "\n".join(l for l in self.secao(texto).splitlines() if l.startswith("|"))

    def test_sem_resposta_indica_so_o_trabalho_acompanhado(self):
        tabela = self.tabela(self.perfil_com())
        self.assertIn("`/bmad-agent-dev`", tabela)
        self.assertNotIn("bmad-loop", tabela)
        self.assertNotIn("CrewAI", tabela)

    def test_so_pergunta_sobre_aprovacao_quando_ha_execucao_sem_supervisao(self):
        self.assertNotIn("`C03`", self.perfil_com(C01="1", C02="1"))

    def test_loop_no_claude_code_indica_bmad_loop_e_o_preflight(self):
        texto = self.perfil_com(C01="1,2", C02="2", C03="1")
        self.assertIn("`bmad-loop run`", self.tabela(texto))
        self.assertNotIn("max_parallel", self.tabela(texto))
        self.assertIn("bmad-loop validate", self.roteiro(texto))
        self.assertIn("bmad-loop run --dry-run", self.roteiro(texto))
        self.assertIn("bmad-agent-po", self.roteiro(texto))

    def test_paralelismo_indica_max_parallel(self):
        self.assertIn("max_parallel", self.tabela(self.perfil_com(C01="1", C02="3", C03="2")))

    def test_loop_so_com_opencode_avisa_e_nao_indica_o_loop(self):
        texto = self.perfil_com(C01="2", C02="2", C03="1")
        self.assertNotIn("bmad-loop run", self.tabela(texto))
        self.assertIn("só para o Claude Code", self.secao(texto))
        self.assertNotIn("bmad-loop", self.roteiro(texto))

    def test_sem_autorizacao_nao_indica_execucao_sem_supervisao(self):
        texto = self.perfil_com(C01="1", C02="2,3", C03="3")
        self.assertNotIn("bmad-loop run", self.tabela(texto))
        self.assertIn("sem aprovação", self.secao(texto))

    def test_outro_agente_avisa_sobre_a_versao_do_bmad(self):
        self.assertIn("6.12.4", self.secao(self.perfil_com(C01="1,2")))
        self.assertNotIn("6.12.4", self.secao(self.perfil_com_novo(C01="1")))

    def perfil_com_novo(self, **respostas):
        (self.dir / "docs" / "perfil-do-projeto.md").unlink()
        return self.perfil_com(**respostas)

    def comandos_existem(self, roteiro, arvore):
        citados = set(re.findall(r"`/((?:bmad)[a-z0-9-]*)", roteiro))
        self.assertTrue(citados)
        for nome in citados:
            self.assertTrue((ROOT / arvore / "skills" / nome / "SKILL.md").is_file(), f"{arvore}: {nome}")

    def test_roteiro_do_claude_usa_skills_da_versao_7(self):
        for tipo in ("1", "2"):
            with self.subTest(tipo=tipo):
                (self.dir / "docs" / "perfil-do-projeto.md").unlink(missing_ok=True)
                roteiro = self.roteiro(self.perfil_com(P01=tipo, C01="1", C02="2", C03="1", T04="1"))
                self.assertNotIn("bmad-create-prd", roteiro)
                self.assertIn("bmad-agent-dev", roteiro)
                self.comandos_existem(roteiro, ".claude")

    def test_roteiro_dos_demais_usa_skills_da_versao_6(self):
        roteiro = self.roteiro(self.perfil_com(C01="2", T04="1"))
        self.assertIn("bmad-create-prd", roteiro)
        self.assertNotIn("bmad-agent-po", roteiro)
        self.comandos_existem(roteiro, ".agents")

    def test_freebuff_traz_aviso_de_dados(self):
        self.assertIn("treinamento", self.secao(self.perfil_com(C01="1,3")))

    def test_produto_com_agentes_indica_crewai(self):
        self.assertIn("CrewAI", self.secao(self.perfil_com(C02="4")))

    def test_roteiro_de_delphi_sem_ide_respondida_nao_manda_usar_lazbuild(self):
        pasta = self.dir / "docs"
        pasta.mkdir()
        (pasta / "perfil-do-projeto.md").write_text(
            "- `P01` **t** → legado\n- `T01` **t** → Delphi 7\n", encoding="utf-8")
        saida = self.rodar("--especialistas")
        self.assertNotIn("lazbuild", saida.stdout)
        self.assertIn("compilar o projeto", saida.stdout)

    def test_atualizar_perfil_antigo_acrescenta_agentes_e_orquestracao(self):
        pasta = self.dir / "docs"
        pasta.mkdir()
        (pasta / "perfil-do-projeto.md").write_text(
            "# Perfil do projeto\n\n- **Situação:** pendente\n- **Atualizado em:** 2026-12-01\n\n"
            "## Identificação\n\n- `P01` **O projeto é novo ou legado?** → novo _(usuário)_\n\n"
            "anotação escrita à mão\n", encoding="utf-8")
        saida = self.rodar("--atualizar", entrada="")
        self.assertEqual(saida.returncode, 0, saida.stderr)
        self.assertIn("anotação escrita à mão", self.perfil())
        self.assertIn("`C01`", self.perfil())
        self.assertIn("`C02`", self.perfil())

    def test_skills_citadas_por_orquestradores_existem(self):
        dados = tomllib.loads(PERGUNTAS.read_text(encoding="utf-8"))
        citadas = {n for o in dados["orquestrador"] for n in re.findall(r"/(bmad[a-z0-9-]*)", o["nome"] + o["usar_para"])}
        self.assertTrue(citadas)
        for nome in citadas:
            self.assertTrue(
                any((ROOT / a / "skills" / nome / "SKILL.md").is_file() for a in (".claude", ".agents")), nome)


if __name__ == "__main__":
    unittest.main()
