"""O repositório como produto: sem sobras quebradas, com documentos e CI em ordem."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CI = ROOT / ".github" / "workflows" / "testes.yml"


def ler(caminho):
    return caminho.read_text(encoding="utf-8")


def documentos():
    """Documentos mantidos à mão (as skills de terceiros ficam de fora)."""
    nomes = list(ROOT.glob("*.md"))
    nomes += ROOT.glob("_bmad-output/*.md")
    nomes += ROOT.glob("docs/**/*.md")
    nomes += ROOT.glob("licencas/*.md")
    return sorted(set(nomes))


def sem_codigo(texto):
    return re.sub(r"(?ms)^\s*```.*?^\s*```", "", texto)


class Foco(unittest.TestCase):
    def test_sem_o_aplicativo_de_exemplo_quebrado(self):
        for nome in ("app", "modules", "Dockerfile", "pyproject.toml", ".env.example"):
            with self.subTest(nome=nome):
                self.assertFalse((ROOT / nome).exists(), nome)
        self.assertFalse((ROOT / "tests" / "test_onboarding.py").exists())

    def test_registros_antigos_ficam_no_historico(self):
        soltos = [
            p.name for p in (ROOT / "_bmad-output").glob("*.md")
            if re.match(r"(audit-report|session-log|update-plan)-", p.name)
        ]
        self.assertEqual(soltos, [])


class FimDeLinha(unittest.TestCase):
    def test_scripts_de_shell_chegam_com_lf_no_windows(self):
        """Com CRLF, o bash do Linux e do WSL não executa o script."""
        self.assertTrue((ROOT / ".gitattributes").is_file(), "falta .gitattributes")
        self.assertIn("*.sh text eol=lf", ler(ROOT / ".gitattributes"))


class Documentos(unittest.TestCase):
    def test_comunidade(self):
        esperado = {
            "SECURITY.md": ("Report a vulnerability",),
            "CONTRIBUTING.md": ("unittest discover", "licencas/", "pull request"),
            "CHANGELOG.md": ("## [Não publicado]",),
            "CODE_OF_CONDUCT.md": ("SECURITY.md",),
            ".github/dependabot.yml": ("github-actions", "/coolify-tg-relay"),
        }
        for nome, trechos in esperado.items():
            with self.subTest(nome=nome):
                self.assertTrue((ROOT / nome).is_file(), f"falta {nome}")
                texto = ler(ROOT / nome)
                for trecho in trechos:
                    self.assertIn(trecho, texto)

    def test_links_relativos_existem(self):
        quebrados = []
        for doc in documentos():
            for alvo in re.findall(r"\]\(([^)\s]+)\)", sem_codigo(ler(doc))):
                if re.match(r"[a-z]+:|#|<", alvo, re.I):
                    continue
                if not (doc.parent / alvo.split("#")[0]).exists():
                    quebrados.append(f"{doc.relative_to(ROOT)} -> {alvo}")
        self.assertEqual(quebrados, [])

    def test_caminhos_citados_existem(self):
        """Quem move um documento precisa acertar as menções nos guias em uso."""
        quebrados = []
        for doc in documentos():
            relativo = doc.relative_to(ROOT).as_posix()
            if relativo.startswith("docs/") or relativo == "CHANGELOG.md":
                continue
            padrao = r"(?<![\w/.-])((?:_bmad-output|docs/historico)/[\w.-]+\.md)\b"
            for alvo in re.findall(padrao, ler(doc)):
                if not (ROOT / alvo).is_file():
                    quebrados.append(f"{relativo} -> {alvo}")
        self.assertEqual(quebrados, [])


class ModelosDoGitHub(unittest.TestCase):
    def test_formularios_de_issue_e_modelo_de_pr(self):
        pasta = ROOT / ".github" / "ISSUE_TEMPLATE"
        for nome in ("problema.yml", "ideia.yml"):
            with self.subTest(nome=nome):
                self.assertTrue((pasta / nome).is_file(), f"falta {nome}")
                texto = ler(pasta / nome)
                for chave in ("name:", "description:", "body:"):
                    self.assertRegex(texto, rf"(?m)^{chave}")
                self.assertIn("dados pessoais", texto)
        self.assertIn("SECURITY.md", ler(pasta / "config.yml"))
        self.assertIn("unittest discover", ler(ROOT / ".github" / "pull_request_template.md"))


class IntegracaoContinua(unittest.TestCase):
    def test_roda_nos_dois_sistemas_com_privilegio_minimo(self):
        self.assertTrue(CI.is_file(), "falta o workflow de testes")
        texto = ler(CI)
        for trecho in ("ubuntu-latest", "windows-latest", "pull_request", "unittest discover"):
            self.assertIn(trecho, texto)
        self.assertRegex(texto, r"(?m)^permissions:\n  contents: read$")

    def test_actions_fixadas_por_commit(self):
        usos = re.findall(r"(?m)^\s*(?:- )?uses:\s*(\S+)", ler(CI))
        self.assertTrue(usos)
        for uso in usos:
            with self.subTest(uso=uso):
                self.assertRegex(uso, r"@[0-9a-f]{40}$")
                self.assertIn(uso.split("@")[0], ler(ROOT / "licencas" / "README.md"))


if __name__ == "__main__":
    unittest.main()
