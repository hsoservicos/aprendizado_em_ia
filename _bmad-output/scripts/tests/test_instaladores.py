"""Os instaladores preparam a máquina; quem leva a base ao projeto é o adotar-base.py."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "_bmad-output" / "scripts"
LINUX = SCRIPTS / "install-linux.sh"
WINDOWS = SCRIPTS / "install-windows.ps1"
PWSH = os.environ.get("PWSH") or shutil.which("pwsh")


class Conteudo(unittest.TestCase):
    def test_nenhum_download_de_repositorio_inexistente(self):
        for arquivo in (*SCRIPTS.glob("*.sh"), *SCRIPTS.glob("*.ps1"), *ROOT.glob("_bmad-output/*.md")):
            with self.subTest(arquivo=arquivo.name):
                self.assertNotIn("anomalyco/rtk", arquivo.read_text(encoding="utf-8-sig"))

    def test_nao_instalam_um_bmad_avulso(self):
        """Um _bmad/ instalado à parte faz o adotar-base.py recusar o projeto."""
        for arquivo in (LINUX, WINDOWS):
            with self.subTest(arquivo=arquivo.name):
                texto = arquivo.read_text(encoding="utf-8-sig")
                self.assertNotIn("bmad-method", texto)
                self.assertIn("adotar-base.py", texto)

    @unittest.skipUnless(shutil.which("shellcheck"), "precisa do shellcheck")
    def test_shellcheck_sem_avisos(self):
        scripts = sorted(str(p) for p in SCRIPTS.glob("*.sh"))
        r = subprocess.run(["shellcheck", "-S", "warning", *scripts], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)


@unittest.skipUnless(os.name == "posix" and shutil.which("bash"), "precisa de bash")
class Linux(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.casa = Path(pasta.name) / "casa"
        self.bin = Path(pasta.name) / "bin"
        self.casa.mkdir()
        self.bin.mkdir()
        self.registro = Path(pasta.name) / "chamadas"

    def falso(self, *nomes):
        for nome in nomes:
            arquivo = self.bin / nome
            arquivo.write_text(f'#!/bin/sh\necho "{nome} $*" >> "{self.registro}"\n', encoding="utf-8")
            arquivo.chmod(0o755)

    def rodar(self, *args, entrada=""):
        """PATH só com os falsos: tudo aparece como ausente e nada real é executado."""
        return subprocess.run(
            [shutil.which("bash"), str(LINUX), *args], input=entrada, capture_output=True,
            text=True, encoding="utf-8", timeout=60,
            env={"PATH": str(self.bin), "HOME": str(self.casa)},
        )

    def chamadas(self):
        return self.registro.read_text(encoding="utf-8") if self.registro.exists() else ""

    def test_simular_mostra_os_comandos_e_nao_executa(self):
        self.falso("sudo", "curl", "npm")
        r = self.rodar("--simular", "--agente", "claude")
        self.assertEqual(r.returncode, 0, r.stderr)
        for trecho in ("apt-get install", "astral.sh/uv", "@anthropic-ai/claude-code", "adotar-base.py"):
            self.assertIn(trecho, r.stdout)
        self.assertNotIn("@opencode/cli", r.stdout)
        self.assertEqual(self.chamadas(), "")
        self.assertEqual(list(self.casa.iterdir()), [])

    def test_sem_confirmacao_nao_executa(self):
        self.falso("sudo", "curl", "npm")
        for resposta in ("", "n\n"):
            with self.subTest(resposta=resposta):
                r = self.rodar(entrada=resposta)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(self.chamadas(), "")

    def test_opcao_desconhecida(self):
        self.assertEqual(self.rodar("--nao-existe").returncode, 2)
        self.assertEqual(self.rodar("--agente", "outro").returncode, 2)


@unittest.skipUnless(PWSH, "precisa do pwsh")
class Windows(unittest.TestCase):
    def test_simular_lista_cada_componente(self):
        r = subprocess.run(
            [PWSH, "-NoProfile", "-NonInteractive", "-File", str(WINDOWS), "-Simular", "-Agente", "todos"],
            capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        for nome in ("git", "python", "node", "uv", "rg", "gh", "claude", "opencode"):
            self.assertRegex(r.stdout, rf"(?m)^(ok|falta): {nome}\b")
        self.assertIn("adotar-base.py", r.stdout)

    def test_usa_o_winget_com_identificadores_exatos(self):
        texto = WINDOWS.read_text(encoding="utf-8-sig")
        for ident in ("Git.Git", "Python.Python.3.13", "OpenJS.NodeJS.LTS", "astral-sh.uv",
                      "BurntSushi.ripgrep.MSVC", "GitHub.cli"):
            self.assertIn(ident, texto)
        self.assertNotIn("DownloadString", texto)


if __name__ == "__main__":
    unittest.main()
