"""Tirar a base de um projeto sem apagar nada que seja do usuário."""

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
REGISTRO = "licencas-da-base/arquivos-instalados.json"


def adotar(*argumentos, env=None):
    return subprocess.run(
        [sys.executable, str(ADOTAR), *map(str, argumentos)],
        capture_output=True, text=True, encoding="utf-8", timeout=300, env=env,
    )


@unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "precisa do clone com git")
class Base(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.fora = Path(pasta.name)
        self.projeto = self.fora / "loja"
        self.projeto.mkdir()

    def escrever(self, nome, conteudo):
        caminho = self.projeto / nome
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_bytes(conteudo.encode("utf-8"))

    def retrato(self):
        return {p.relative_to(self.projeto).as_posix(): p.read_bytes()
                for p in self.projeto.rglob("*") if p.is_file()}

    def ok(self, *opcoes, **extra):
        r = adotar(self.projeto, *opcoes, **extra)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r


class Remover(Base):
    def test_volta_ao_que_era(self):
        self.escrever("AGENTS.md", "regras da equipe\n")
        self.escrever(".gitignore", "dist/")
        self.escrever("src/main.pas", "unit main;\n")
        antes = self.retrato()
        self.ok()
        self.ok("--remover")
        self.assertEqual(self.retrato(), antes)
        self.assertEqual(sorted(p.name for p in self.projeto.iterdir()), [".gitignore", "AGENTS.md", "src"])

    def test_remove_o_gitignore_que_criou(self):
        self.ok("--agente", "claude")
        self.ok("--remover")
        self.assertEqual(list(self.projeto.iterdir()), [])

    def test_mantem_o_que_voce_alterou(self):
        self.ok("--agente", "claude")
        self.escrever("AGENTS.md", "minhas regras\n")
        r = self.ok("--remover")
        self.assertEqual(self.retrato()["AGENTS.md"], b"minhas regras\n")
        self.assertIn("AGENTS.md", r.stdout)
        self.assertFalse((self.projeto / "CLAUDE.md").exists())

    def test_fim_de_linha_do_windows_nao_conta_como_alteracao(self):
        self.ok("--agente", "claude")
        for nome in ("CLAUDE.md", ".gitignore"):
            caminho = self.projeto / nome
            em_lf = caminho.read_bytes().replace(b"\r\n", b"\n")
            caminho.write_bytes(em_lf.replace(b"\n", b"\r\n"))
        self.ok("--remover")
        self.assertEqual(list(self.projeto.iterdir()), [])

    def test_soma_instalacoes_sucessivas(self):
        self.ok("--agente", "claude")
        self.ok("--agente", "todos")
        self.ok("--remover")
        self.assertEqual(list(self.projeto.iterdir()), [])

    def test_simular_nao_remove(self):
        self.ok("--agente", "claude")
        antes = self.retrato()
        r = self.ok("--remover", "--simular")
        self.assertEqual(self.retrato(), antes)
        self.assertIn("Seriam removidos", r.stdout)

    def test_caches_gerados_nao_impedem_instalar_de_novo(self):
        self.ok("--agente", "claude")
        self.escrever("_bmad/render/x/workflow.md", "gerado\n")
        self.escrever("_bmad/scripts/__pycache__/x.pyc", "gerado\n")
        self.ok("--remover")
        self.assertFalse((self.projeto / "_bmad").exists())
        self.ok("--agente", "claude")

    def test_registro_adulterado_nao_apaga_fora_do_projeto(self):
        self.ok("--agente", "claude")
        alvo = self.fora / "importante.txt"
        alvo.write_text("não apague\n", encoding="utf-8")
        registro = self.projeto / REGISTRO
        dados = json.loads(registro.read_text(encoding="utf-8"))
        digest = next(iter(dados["arquivos"].values()))
        dados["arquivos"]["../importante.txt"] = digest
        dados["arquivos"][str(alvo)] = digest
        registro.write_text(json.dumps(dados), encoding="utf-8")
        self.ok("--remover")
        self.assertTrue(alvo.is_file())

    def test_sem_registro_nao_remove_nada(self):
        self.escrever("_bmad/x", "x\n")
        antes = self.retrato()
        r = adotar(self.projeto, "--remover")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("registro", r.stderr)
        self.assertEqual(self.retrato(), antes)


@unittest.skipUnless(os.name == "posix", "o falso rtk é um script de shell")
class GanchoDoRtk(Base):
    def ambiente(self, com_rtk):
        pasta = self.fora / "bin"
        pasta.mkdir(exist_ok=True)
        (pasta / "git").exists() or (pasta / "git").symlink_to(shutil.which("git"))
        if com_rtk:
            (pasta / "rtk").write_text("#!/bin/sh\n", encoding="utf-8")
            (pasta / "rtk").chmod(0o755)
        return {**os.environ, "PATH": str(pasta)}

    def comandos(self):
        ajustes = json.loads((self.projeto / ".claude" / "settings.json").read_text(encoding="utf-8"))
        return [h["command"] for grupos in ajustes.get("hooks", {}).values()
                for grupo in grupos for h in grupo["hooks"]]

    def test_sem_rtk_nao_leva_o_gancho(self):
        r = self.ok("--agente", "claude", env=self.ambiente(com_rtk=False))
        self.assertNotIn("rtk hook claude", self.comandos())
        self.assertIn("RTK", r.stdout)

    def test_com_rtk_leva_o_gancho(self):
        self.ok("--agente", "claude", env=self.ambiente(com_rtk=True))
        self.assertIn("rtk hook claude", self.comandos())


if __name__ == "__main__":
    unittest.main()
