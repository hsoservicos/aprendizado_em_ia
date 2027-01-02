"""Levar a base para um projeto existente não pode estragar o que já está lá."""

import argparse
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADOTAR = ROOT / "_bmad-output" / "scripts" / "adotar-base.py"


def adotar(*argumentos):
    return subprocess.run(
        [sys.executable, str(ADOTAR), *map(str, argumentos)],
        capture_output=True, text=True, encoding="utf-8", timeout=300,
    )


def arquivos(pasta):
    return sorted(p.relative_to(pasta).as_posix() for p in pasta.rglob("*") if p.is_file())


@unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "precisa do clone com git")
class AdotarBase(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.projeto = Path(pasta.name) / "loja-legada"
        self.projeto.mkdir()

    def ler(self, nome):
        return (self.projeto / nome).read_text(encoding="utf-8")

    def test_copia_skills_scripts_e_instrucoes(self):
        resultado = adotar(self.projeto)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        for nome in (
            "AGENTS.md", "CLAUDE.md", ".editorconfig",
            ".claude/skills/bmad/SKILL.md",
            ".claude/skills/bmad-project-profile/references/perguntas.toml",
            ".agents/skills/bmad-project-profile/SKILL.md",
            "_bmad/scripts/render_skill.py", "_bmad/v6/scripts/render_skill.py",
            "_bmad-output/scripts/project-init-questionnaire.py",
        ):
            self.assertTrue((self.projeto / nome).is_file(), nome)
        for fora in ("app", "coolify-tg-relay", "README.md", ".claude/settings.local.json",
                     "_bmad-output/scripts/tests"):
            self.assertFalse((self.projeto / fora).exists(), fora)

    def test_nao_leva_nomes_da_base_nem_permissoes(self):
        self.assertEqual(adotar(self.projeto).returncode, 0)
        for nome in ("AGENTS.md", "_bmad/config.toml", "_bmad/config.user.toml",
                     "_bmad/core/config.yaml", "_bmad/bmm/config.yaml"):
            self.assertNotIn("Hsantos", self.ler(nome), nome)
        self.assertIn('project_name = "loja-legada"', self.ler("_bmad/config.toml"))
        self.assertIn("project_name: loja-legada", self.ler("_bmad/bmm/config.yaml"))
        self.assertNotIn("## Project State", self.ler("AGENTS.md"))
        self.assertNotIn("permissions", json.loads(self.ler(".claude/settings.json")))

    def test_leva_as_licencas_sem_criar_license_no_projeto(self):
        self.assertEqual(adotar(self.projeto).returncode, 0)
        for nome in ("README.md", "aprendizado-em-ia.txt", "bmad-method-7.txt", "impeccable.txt"):
            self.assertTrue((self.projeto / "licencas-da-base" / nome).is_file(), nome)
        self.assertFalse((self.projeto / "LICENSE").exists())
        self.assertFalse((self.projeto / "licencas").exists())

    def test_nunca_sobrescreve_e_avisa(self):
        (self.projeto / "AGENTS.md").write_text("regras da equipe\n", encoding="utf-8")
        (self.projeto / ".gitignore").write_text("dist/", encoding="utf-8")
        resultado = adotar(self.projeto)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(self.ler("AGENTS.md"), "regras da equipe\n")
        self.assertIn("AGENTS.md", resultado.stdout)
        linhas = self.ler(".gitignore").splitlines()
        self.assertEqual(linhas[0], "dist/")
        self.assertIn("_bmad/render/", linhas)
        self.assertIn("**/skills/asd-ste100/references/*.pdf", linhas)

    def test_avisa_quando_o_claude_md_nao_importa_o_agents_md(self):
        (self.projeto / "CLAUDE.md").write_text("# equipe\n", encoding="utf-8")
        self.assertIn("@AGENTS.md", adotar(self.projeto).stdout)
        (self.projeto / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
        self.assertNotIn("@AGENTS.md", adotar(self.projeto).stdout)

    def test_saida_redirecionada_no_windows_sai_em_utf8(self):
        """No Windows, saída redirecionada usa cp1252 se o script não escolher a codificação."""
        (self.projeto / "CLAUDE.md").write_text("# equipe\n", encoding="utf-8")
        r = subprocess.run(
            [sys.executable, str(ADOTAR), str(self.projeto), "--simular"],
            capture_output=True, timeout=300, env={**os.environ, "PYTHONIOENCODING": "cp1252"},
        )
        self.assertEqual(r.returncode, 0, r.stderr.decode("utf-8", "replace"))
        self.assertIn("Atenção", r.stdout.decode("utf-8"))

    def existe(self, nome):
        return (self.projeto / nome).exists()

    def adotar_ok(self, *opcoes):
        r = adotar(self.projeto, *opcoes)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def extras(self):
        return [n for n in arquivos(self.projeto)
                if n.startswith((".claude/", ".agents/", ".opencode/"))
                and ("impeccable" in n or "/waves-" in n)]

    def renderizar(self, arvore, scripts):
        """Nenhuma skill do perfil pode depender de arquivo que ficou de fora."""
        pastas = sorted(p.parent for p in self.projeto.glob(f"{arvore}/skills/*/workflow.md"))
        self.assertTrue(pastas)
        for pasta in pastas:
            with self.subTest(skill=pasta.name):
                r = subprocess.run(
                    ["uv", "run", "-q", str(self.projeto / scripts / "render_skill.py"),
                     "--project-root", str(self.projeto), "--skill", str(pasta)],
                    capture_output=True, text=True, encoding="utf-8", timeout=120,
                )
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def questionario(self):
        script = self.projeto / "_bmad-output" / "scripts" / "project-init-questionnaire.py"
        r = subprocess.run(
            [sys.executable, str(script), "--project-root", str(self.projeto), "--modelo"],
            capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_so_claude(self):
        saida = self.adotar_ok("--agente", "claude").stdout
        for nome in ("CLAUDE.md", "AGENTS.md", ".claude/skills/bmad/SKILL.md"):
            self.assertTrue(self.existe(nome), nome)
        for nome in (".agents", ".opencode", "_bmad-output/scripts/opencode-github.sh"):
            self.assertFalse(self.existe(nome), nome)
        self.assertIn("Claude Code", saida)
        self.assertNotIn("OpenCode", saida)
        self.questionario()

    def test_so_opencode(self):
        saida = self.adotar_ok("--agente", "opencode").stdout
        for nome in ("AGENTS.md", ".agents/skills/bmad-help/SKILL.md", ".opencode/opencode.json"):
            self.assertTrue(self.existe(nome), nome)
        for nome in (".claude", "CLAUDE.md"):
            self.assertFalse(self.existe(nome), nome)
        self.assertIn("OpenCode", saida)
        self.assertNotIn("Claude Code", saida)
        self.questionario()

    @unittest.skipUnless(shutil.which("uv"), "precisa do uv")
    def test_skills_do_perfil_claude_renderizam(self):
        self.adotar_ok("--agente", "claude", "--sem-extras")
        self.renderizar(".claude", "_bmad/scripts")

    @unittest.skipUnless(shutil.which("uv"), "precisa do uv")
    def test_skills_do_perfil_opencode_renderizam(self):
        self.adotar_ok("--agente", "opencode", "--sem-extras")
        self.renderizar(".agents", "_bmad/v6/scripts")

    def test_sem_extras(self):
        self.adotar_ok("--sem-extras")
        self.assertEqual(self.extras(), [])
        self.assertTrue(self.existe(".claude/skills/bmad/SKILL.md"))
        self.assertTrue(self.existe(".agents/skills/bmad-help/SKILL.md"))

    def test_atualizar_mantem_o_perfil_escolhido(self):
        self.adotar_ok("--agente", "claude", "--sem-extras")
        antes = arquivos(self.projeto)
        self.adotar_ok()
        self.assertEqual(arquivos(self.projeto), antes)

    def test_trocar_de_perfil_acrescenta_o_que_faltava(self):
        self.adotar_ok("--agente", "claude", "--sem-extras")
        self.adotar_ok("--agente", "todos", "--extras")
        self.assertTrue(self.existe(".agents/skills/bmad-help/SKILL.md"))
        self.assertTrue(self.existe(".claude/skills/impeccable/SKILL.md"))
        self.adotar_ok()
        self.assertTrue(self.existe(".opencode/opencode.json"))

    def test_simular_nao_registra_perfil(self):
        self.adotar_ok("--agente", "claude", "--simular")
        self.assertEqual(arquivos(self.projeto), [])

    def test_repetir_nao_muda_nada(self):
        self.assertEqual(adotar(self.projeto).returncode, 0)
        antes = {n: (self.projeto / n).read_bytes() for n in arquivos(self.projeto)}
        self.assertEqual(adotar(self.projeto).returncode, 0)
        depois = {n: (self.projeto / n).read_bytes() for n in arquivos(self.projeto)}
        self.assertEqual(antes, depois)

    def test_recusa_projeto_que_ja_usa_bmad_para_nao_misturar(self):
        (self.projeto / "_bmad" / "core").mkdir(parents=True)
        (self.projeto / "_bmad" / "core" / "config.yaml").write_text("x\n", encoding="utf-8")
        resultado = adotar(self.projeto)
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("já usa o BMad", resultado.stderr)
        self.assertEqual(len(arquivos(self.projeto)), 1)
        self.assertEqual(adotar(self.projeto, "--forcar").returncode, 0)

    def test_simular_nao_grava(self):
        resultado = adotar(self.projeto, "--simular")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(arquivos(self.projeto), [])

    def test_recusa_destino_inexistente_ou_a_propria_base(self):
        for destino in (self.projeto / "nao-existe", ROOT, ROOT / "app"):
            resultado = adotar(destino, "--simular")
            self.assertNotEqual(resultado.returncode, 0, destino)


class HooksLocaisDaBase(unittest.TestCase):
    """`bmad-loop init` grava na base um caminho que só vale na máquina dela."""

    def test_hooks_de_loop_nao_vao_para_o_projeto(self):
        spec = importlib.util.spec_from_file_location("adotar_base", ADOTAR)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)

        def hook(comando):
            return {"hooks": [{"type": "command", "command": comando}]}

        texto = json.dumps({"permissions": {"allow": []}, "hooks": {
            "PreToolUse": [hook("rtk hook claude")],
            "Stop": [hook("/home/alguem/.local/bin/bmad-loop relay Stop")],
        }})
        for com_permissoes in (False, True):
            args = argparse.Namespace(com_permissoes=com_permissoes)
            ajustes = json.loads(modulo.adaptado(".claude/settings.json", texto, args))
            self.assertEqual(list(ajustes["hooks"]), ["PreToolUse"])
            self.assertEqual("permissions" in ajustes, com_permissoes)


if __name__ == "__main__":
    unittest.main()
