"""Skill asd-ste100: completa nas duas árvores, sem o PDF da norma e com o roteiro conferido."""

import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKILL = ROOT / ".claude" / "skills" / "asd-ste100"
ESPELHO = ROOT / ".agents" / "skills" / "asd-ste100"
sys.dont_write_bytecode = True


def modulo():
    spec = importlib.util.spec_from_file_location("video_asd", SKILL / "scripts" / "video_asd.py")
    carregado = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(carregado)
    return carregado


def conteudo(pasta):
    return {str(p.relative_to(pasta)): p.read_bytes() for p in pasta.rglob("*")
            if p.is_file() and p.suffix != ".pdf" and "__pycache__" not in p.parts}


class Skill(unittest.TestCase):
    def test_as_duas_arvores_sao_iguais(self):
        self.assertTrue((SKILL / "SKILL.md").is_file())
        self.assertEqual(conteudo(SKILL), conteudo(ESPELHO))

    def test_toda_referencia_citada_existe_e_toda_existente_e_citada(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        citadas = set(re.findall(r"references/([\w-]+\.md)", texto))
        self.assertEqual(citadas, {p.name for p in (SKILL / "references").glob("*.md")})
        self.assertIn("processo.md", citadas)

    @unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "precisa do clone com git")
    def test_pdf_da_norma_nao_entra_no_repositorio(self):
        def git(*args):
            return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)

        self.assertNotIn(".pdf", git("ls-files", "*asd-ste100*").stdout.lower())
        for arvore in (".claude", ".agents"):
            nome = f"{arvore}/skills/asd-ste100/references/ASD-STE100_ISSUE9.pdf"
            self.assertEqual(git("check-ignore", "-q", nome).returncode, 0, nome)


class Roteiro(unittest.TestCase):
    def test_aponta_frase_com_mais_de_20_palavras(self):
        longa = " ".join(["palavra"] * 21) + "."
        curta = "O Python 3.14 roda este script."
        self.assertEqual(modulo().frases_longas(f"{curta} {longa}"), [(21, longa)])

    def test_exemplo_que_acompanha_a_skill_cumpre_a_regra(self):
        m = modulo()
        roteiro = m.carregar_roteiro(SKILL / "scripts" / "roteiro-exemplo.toml")
        self.assertGreaterEqual(len(roteiro["cenas"]), 2)
        self.assertEqual(m.conferir(roteiro), [])

    def test_roteiro_sem_cenas_ou_sem_texto_e_recusado(self):
        m = modulo()
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "r.toml"
            for ruim in ('titulo = "x"\n', 'titulo = "x"\n[[cenas]]\ntitulo = "a"\n'):
                arquivo.write_text(ruim, encoding="utf-8")
                with self.assertRaises(ValueError):
                    m.carregar_roteiro(arquivo)


if __name__ == "__main__":
    unittest.main()
