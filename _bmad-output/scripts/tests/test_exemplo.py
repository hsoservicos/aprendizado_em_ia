"""O exemplo do começo ao fim é executável: o documento não pode divergir dos scripts."""

import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOC = ROOT / "docs" / "exemplo-de-uso.md"
SCRIPTS = ROOT / "_bmad-output" / "scripts"
PERGUNTAS = ROOT / ".claude" / "skills" / "bmad-project-profile" / "references" / "perguntas.toml"


def bloco(marca):
    """Conteúdo do bloco de código ou da tabela que vem depois de `<!-- teste: marca -->`."""
    texto = DOC.read_text(encoding="utf-8")
    achado = re.search(rf"<!-- teste: {marca} -->\n+(?:```\w*\n(.*?)\n```|((?:\|.*\n)+))", texto, re.S)
    assert achado, f"falta o bloco '{marca}' no exemplo"
    return achado.group(1) or achado.group(2)


def respostas():
    linhas = re.findall(r"(?m)^\| `([A-Z]\d\d)` \| .*? \| `(.*?)` \|$", bloco("respostas"))
    return dict(linhas)


def rodar(script, *argumentos, entrada=None):
    return subprocess.run(
        [sys.executable, str(script), *map(str, argumentos)],
        input=entrada, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )


@unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "precisa do clone com git")
class ExemploDeUso(unittest.TestCase):
    def test_as_respostas_cobrem_as_perguntas_essenciais(self):
        with PERGUNTAS.open("rb") as arquivo:
            perguntas = tomllib.load(arquivo)["pergunta"]
        essenciais = [p["id"] for p in perguntas if p.get("essencial")]
        self.assertEqual(list(respostas()), essenciais)

    def test_o_exemplo_produz_o_perfil_mostrado(self):
        with tempfile.TemporaryDirectory() as pasta:
            projeto = Path(pasta) / "estoque"
            projeto.mkdir()
            (projeto / "estoque.lpr").write_text(bloco("programa") + "\n", encoding="utf-8")

            r = rodar(SCRIPTS / "adotar-base.py", projeto, "--agente", "claude", "--sem-extras")
            self.assertEqual(r.returncode, 0, r.stderr)

            questionario = projeto / "_bmad-output" / "scripts" / "project-init-questionnaire.py"
            entrada = "\n".join([*respostas().values(), "s"]) + "\n"
            r = rodar(questionario, "--project-root", projeto, "--essencial", entrada=entrada)
            self.assertEqual(r.returncode, 0, r.stderr)

            perfil = (projeto / "docs" / "perfil-do-projeto.md").read_text(encoding="utf-8")
            for linha in bloco("perfil").splitlines():
                if linha.strip() and linha.strip() != "...":
                    with self.subTest(linha=linha):
                        self.assertIn(linha, perfil)


if __name__ == "__main__":
    unittest.main()
