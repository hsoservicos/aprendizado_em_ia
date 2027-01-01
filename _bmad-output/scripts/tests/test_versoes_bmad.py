"""BMad 7 é só do Claude Code: o que é da v6 não pode reverter isso."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "_bmad-output" / "scripts"


@unittest.skipUnless(os.name == "posix" and shutil.which("sh"), "precisa de shell POSIX")
class ScriptDoWaves(unittest.TestCase):
    def test_recusa_projeto_em_bmad_7_sem_chamar_o_waves(self):
        with tempfile.TemporaryDirectory() as pasta:
            projeto = Path(pasta) / "projeto"
            (projeto / "_bmad").mkdir(parents=True)
            (projeto / ".claude" / "skills" / "bmad").mkdir(parents=True)
            (projeto / ".claude" / "skills" / "bmad" / "SKILL.md").write_text("v7", encoding="utf-8")
            marca = Path(pasta) / "chamado"
            falso = Path(pasta) / "waves"
            falso.write_text(f'#!/bin/sh\ntouch "{marca}"\n', encoding="utf-8")
            falso.chmod(0o755)
            resultado = subprocess.run(
                ["sh", str(SCRIPTS / "waves-wire-project.sh"), str(projeto)],
                env={"PATH": f"{pasta}:/usr/bin:/bin"}, capture_output=True, text=True, timeout=30,
            )
            self.assertNotEqual(resultado.returncode, 0)
            self.assertIn("bmad-loop", resultado.stderr)
            self.assertFalse(marca.exists())


def versionado(nome):
    """O que vai para o repositório (índice do Git); hooks locais do `bmad-loop init` não contam."""
    try:
        return subprocess.run(
            ["git", "-C", str(ROOT), "show", f":{nome}"],
            capture_output=True, encoding="utf-8", check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return (ROOT / nome).read_text(encoding="utf-8")


class SeparacaoDasVersoes(unittest.TestCase):
    def test_skills_dos_demais_agentes_usam_os_scripts_v6(self):
        erradas = [
            str(p.relative_to(ROOT)) for p in (ROOT / ".agents").rglob("*")
            if p.is_file() and b"_bmad/scripts/" in p.read_bytes()
        ]
        self.assertEqual(erradas, [])
        for nome in ("render_skill.py", "resolve_config.py", "resolve_customization.py", "memlog.py"):
            self.assertTrue((ROOT / "_bmad" / "v6" / "scripts" / nome).is_file(), nome)

    def test_claude_code_tem_a_versao_7_sem_o_waves(self):
        skills = ROOT / ".claude" / "skills"
        self.assertTrue((skills / "bmad" / "scripts" / "setup.py").is_file())
        self.assertEqual(sorted(p.name for p in skills.glob("waves-*")), [])
        ajustes = (ROOT / ".claude" / "settings.json").read_text(encoding="utf-8")
        self.assertNotIn("waves relay", ajustes)


class BaseClonavel(unittest.TestCase):
    """O que vai para o repositório precisa funcionar em outra máquina."""

    def test_ajustes_do_claude_nao_trazem_caminho_de_usuario_nem_registro_de_loop(self):
        ajustes = versionado(".claude/settings.json")
        self.assertNotRegex(ajustes, r"/home/|/Users/|[A-Za-z]:\\\\Users")
        self.assertNotIn(" relay ", ajustes)


if __name__ == "__main__":
    unittest.main()
