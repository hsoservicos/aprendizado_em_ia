"""O que o repositório distribui vai acompanhado da licença; dependência nova é registrada."""

import re
import shutil
import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LICENCAS = ROOT / "licencas"

# componente redistribuído -> (caminho que prova a presença, textos obrigatórios)
COMPONENTES = {
    "BMad Method 7": (".claude/skills/bmad/SKILL.md", {"bmad-method-7.txt": "BMad Code"}),
    "BMad Method 6": (".agents/skills/bmad-help", {"bmad-method-6.txt": "BMad Code"}),
    "bmad-loop": (".claude/skills/bmad-loop-setup", {"bmad-loop.txt": "BMad Code"}),
    "Impeccable": (
        ".claude/skills/impeccable/SKILL.md",
        {"impeccable.txt": "Apache License", "impeccable-NOTICE.md": "Third-Party Notices"},
    ),
    "modern-screenshot": (
        ".claude/skills/impeccable/scripts/modern-screenshot.umd.js",
        {"modern-screenshot.txt": "MIT License"},
    ),
    "Riaworks Waves": (".agents/skills/waves-setup", {"riaworks-waves.txt": "riaworks"}),
    "asd-ste100": (".claude/skills/asd-ste100/SKILL.md", {"asd-ste100-skill.txt": "Nuel Young"}),
}
DE_TERCEIROS = re.compile(r"\.(min\.js|umd\.js|whl|jar|dll|so|exe|woff2?|ttf|otf)$", re.IGNORECASE)


def ler(caminho):
    return caminho.read_text(encoding="utf-8")


class Licencas(unittest.TestCase):
    def test_projeto_tem_licenca_mit_e_copia_para_quem_adota(self):
        licenca = ler(ROOT / "LICENSE")
        self.assertIn("MIT License", licenca)
        self.assertEqual(licenca, ler(LICENCAS / "aprendizado-em-ia.txt"))

    def test_cada_componente_redistribuido_leva_o_texto_da_licenca(self):
        compilacao = ler(LICENCAS / "README.md")
        for nome, (marca, textos) in COMPONENTES.items():
            if not (ROOT / marca).exists():
                continue
            with self.subTest(componente=nome):
                self.assertIn(nome.split()[0], compilacao)
                for arquivo, trecho in textos.items():
                    self.assertIn(trecho, ler(LICENCAS / arquivo), arquivo)
                    self.assertIn(arquivo, compilacao)

    def test_toda_dependencia_python_esta_registrada(self):
        compilacao = ler(LICENCAS / "README.md").lower()
        for projeto in ("pyproject.toml", "coolify-tg-relay/pyproject.toml"):
            dados = tomllib.loads(ler(ROOT / projeto))
            grupos = [dados["project"]["dependencies"],
                      *dados["project"].get("optional-dependencies", {}).values(),
                      *dados.get("dependency-groups", {}).values()]
            for requisito in (r for grupo in grupos for r in grupo):
                nome = re.match(r"[A-Za-z0-9_.-]+", requisito).group(0).lower()
                self.assertIn(f"| {nome} |", compilacao, f"{nome} ({projeto})")

    @unittest.skipUnless(shutil.which("git") and (ROOT / ".git").exists(), "precisa do clone com git")
    def test_binario_ou_biblioteca_embutida_esta_registrada(self):
        compilacao = ler(LICENCAS / "README.md")
        rastreados = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True, check=True
        ).stdout.splitlines()
        soltos = sorted({Path(n).name for n in rastreados if DE_TERCEIROS.search(n)}
                        - set(re.findall(r"`([^`]+)`", compilacao)))
        self.assertEqual(soltos, [])

    def test_regra_de_licenca_chega_aos_agentes_e_ao_questionario(self):
        self.assertIn("## Licenciamento", ler(ROOT / "AGENTS.md"))
        for arvore in (".claude", ".agents"):
            dados = tomllib.loads(
                ler(ROOT / arvore / "skills/bmad-project-profile/references/perguntas.toml"))
            politica = next((p for p in dados["pergunta"] if p["id"] == "S05"), {})
            self.assertEqual(politica.get("padrao"), "somente livres ou open source", arvore)


if __name__ == "__main__":
    unittest.main()
