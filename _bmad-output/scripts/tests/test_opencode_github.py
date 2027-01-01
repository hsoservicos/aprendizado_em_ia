"""Lançador do OpenCode com o MCP do GitHub: somente leitura e sem token em arquivo."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

LANCADOR = Path(__file__).resolve().parents[1] / "opencode-github.sh"


@unittest.skipUnless(os.name == "posix" and shutil.which("sh"), "precisa de shell POSIX")
class LancadorOpenCodeGithub(unittest.TestCase):
    def executar(self, gh: str):
        with tempfile.TemporaryDirectory() as pasta:
            saida = Path(pasta) / "capturado"
            falsos = {
                "gh": gh,
                "opencode": f'#!/bin/sh\nprintf "%s\\n" "$*" "$GITHUB_MCP_TOKEN" "$OPENCODE_CONFIG_CONTENT" > "{saida}"\n',
            }
            for nome, corpo in falsos.items():
                arquivo = Path(pasta) / nome
                arquivo.write_text(corpo, encoding="utf-8")
                arquivo.chmod(0o755)
            resultado = subprocess.run(
                ["sh", str(LANCADOR), "--continue"],
                env={"PATH": f"{pasta}:/usr/bin:/bin"},
                capture_output=True,
                text=True,
                timeout=30,
            )
            linhas = saida.read_text(encoding="utf-8").split("\n") if saida.exists() else None
            return resultado, linhas

    def test_abre_em_servidor_proprio_com_github_somente_leitura(self):
        resultado, linhas = self.executar("#!/bin/sh\necho credencial-de-teste\n")
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(linhas[0], "--standalone --continue")
        self.assertEqual(linhas[1], "credencial-de-teste")
        servidor = json.loads(linhas[2])["mcp"]["github"]
        self.assertFalse(servidor["disabled"])
        self.assertEqual(servidor["headers"]["X-MCP-Readonly"], "true")
        self.assertEqual(servidor["headers"]["X-MCP-Lockdown"], "true")
        self.assertEqual(servidor["headers"]["Authorization"], "Bearer {env:GITHUB_MCP_TOKEN}")
        self.assertNotIn("credencial-de-teste", linhas[2])

    def test_sem_login_no_gh_nao_abre_o_opencode(self):
        resultado, linhas = self.executar("#!/bin/sh\nexit 1\n")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIsNone(linhas)
        self.assertIn("gh auth login", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
