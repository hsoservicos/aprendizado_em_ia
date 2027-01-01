"""Testes dos diagnósticos e dos exemplos dos especialistas em Windows e Linux.

Rodar: python3 -m unittest discover -s _bmad-output/scripts/tests
A parte de PowerShell precisa do pwsh no PATH ou na variável PWSH.
"""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = ROOT / "_bmad-output" / "scripts"
SH = SCRIPTS / "diagnostico-linux.sh"
PS1 = SCRIPTS / "diagnostico-windows.ps1"
SKILLS = ROOT / ".claude" / "skills"
PWSH = os.environ.get("PWSH") or shutil.which("pwsh")
SECRETO = "segredo-que-nao-pode-aparecer-7f3a"


def blocos(skill, linguagem):
    for arquivo in sorted((SKILLS / skill).rglob("*.md")):
        texto = arquivo.read_text(encoding="utf-8")
        for numero, bloco in enumerate(re.findall(rf"(?m)^```{linguagem}\n(.*?)^```", texto, re.S), 1):
            if "render_skill.py" not in bloco:  # comando padrão, com marcadores a preencher
                yield f"{arquivo.relative_to(SKILLS)}#{numero}", bloco


@unittest.skipUnless(shutil.which("bash") and os.name == "posix", "precisa de bash")
class Linux(unittest.TestCase):
    def rodar(self):
        temporario = tempfile.TemporaryDirectory()
        self.addCleanup(temporario.cleanup)
        casa = Path(temporario.name)
        ambiente = dict(os.environ, HOME=str(casa), API_TOKEN=SECRETO)
        for nome in ("XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_STATE_HOME"):
            ambiente.pop(nome, None)
        r = subprocess.run(["bash", str(SH)], cwd=casa, env=ambiente,
                           capture_output=True, text=True, encoding="utf-8", timeout=120)
        return r, casa

    def test_relata_as_secoes_sem_erro(self):
        r, _ = self.rodar()
        self.assertEqual(r.returncode, 0, r.stderr)
        for secao in ("Sistema", "Privilégio", "Recursos", "Pendências", "Serviços com falha",
                      "Portas em escuta", "Ferramentas"):
            self.assertIn(f"## {secao}", r.stdout)

    def test_nao_grava_nada_nem_mostra_variaveis_de_ambiente(self):
        r, casa = self.rodar()
        self.assertEqual(sorted(str(p.relative_to(casa)) for p in casa.rglob("*")), [])
        self.assertNotIn(SECRETO, r.stdout + r.stderr)

    def test_nao_usa_comando_que_altera_o_sistema(self):
        codigo = "\n".join(l for l in SH.read_text(encoding="utf-8").splitlines()
                           if not l.lstrip().startswith("#"))
        # só em posição de comando: a palavra dentro de uma mensagem não conta
        inicio = r"(?m)(?:^|[;&|({]|\bthen\b|\bdo\b|\belse\b)\s*"
        comandos = (r"sudo\s", r"rm\s", r"mv\s", r"tee\s", r"apt(-get)?\s+(install|remove|upgrade|update)",
                    r"systemctl\s+(start|stop|restart|enable|disable)", r"kill\s", r"chmod\s")
        for padrao in comandos:
            self.assertIsNone(re.search(inicio + padrao, codigo), padrao)
        redirecionamento = r"(?<![0-9&<>=-])>{1,2}\s*(?!&|/dev/null)[\w/$\"~]"
        self.assertIsNone(re.search(redirecionamento, codigo))

    def test_exemplos_bash_tem_sintaxe_valida(self):
        achados = list(blocos("bmad-linux", "bash"))
        self.assertGreater(len(achados), 10)
        for nome, bloco in achados:
            r = subprocess.run(["bash", "-n"], input=bloco, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, f"{nome}: {r.stderr}")

    @unittest.skipUnless(shutil.which("shellcheck"), "precisa do shellcheck")
    def test_script_passa_no_shellcheck(self):
        r = subprocess.run(["shellcheck", str(SH)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)


class Windows(unittest.TestCase):
    def test_script_tem_bom_para_o_windows_powershell(self):
        self.assertTrue(PS1.read_bytes().startswith(b"\xef\xbb\xbf"))

    def test_todo_ps1_com_acento_tem_bom(self):
        sem_bom = []
        for arquivo in SCRIPTS.glob("*.ps1"):
            dados = arquivo.read_bytes()
            if not dados.isascii() and not dados.startswith(b"\xef\xbb\xbf"):
                sem_bom.append(arquivo.name)
        self.assertEqual(sem_bom, [])

    def pwsh(self, codigo, **extra):
        return subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-Command", codigo],
                              capture_output=True, text=True, encoding="utf-8", timeout=120,
                              env=dict(os.environ, POWERSHELL_TELEMETRY_OPTOUT="1", **extra))

    @unittest.skipUnless(PWSH, "precisa do pwsh")
    def test_exemplos_powershell_tem_sintaxe_valida(self):
        achados = list(blocos("bmad-windows", "powershell"))
        self.assertGreater(len(achados), 10)
        with tempfile.TemporaryDirectory() as pasta:
            nomes = {}
            for i, (nome, bloco) in enumerate(achados):
                (Path(pasta) / f"{i}.ps1").write_text(bloco, encoding="utf-8-sig")
                nomes[f"{i}.ps1"] = nome
            r = self.pwsh(
                "Get-ChildItem $env:PASTA -Filter *.ps1 | ForEach-Object { $e = $null; "
                "[void][System.Management.Automation.Language.Parser]::ParseFile($_.FullName, [ref]$null, [ref]$e); "
                "if ($e) { \"$($_.Name) $($e[0].Message)\" } }", PASTA=pasta)
            self.assertEqual(r.returncode, 0, r.stderr)
            erros = [f"{nomes[l.split()[0]]}: {l}" for l in r.stdout.splitlines() if l.strip()]
            self.assertEqual(erros, [])

    @unittest.skipUnless(PWSH, "precisa do pwsh")
    def test_diagnostico_so_chama_comandos_de_leitura(self):
        r = self.pwsh(
            "$a = [System.Management.Automation.Language.Parser]::ParseFile($env:ALVO, [ref]$null, [ref]$null); "
            "$a.FindAll({ $args[0] -is [System.Management.Automation.Language.CommandAst] }, $true) | "
            "ForEach-Object { $_.GetCommandName() } | Sort-Object -Unique", ALVO=str(PS1))
        self.assertEqual(r.returncode, 0, r.stderr)
        comandos = [c for c in r.stdout.split() if c]
        self.assertGreater(len(comandos), 5)
        leitura = re.compile(r"^(Get|Test|Select|Where|ForEach|Sort|Measure|Format|Join)-|^(Write-Output)$")
        proprios = {"Secao", "Tentar"}
        estranhos = [c for c in comandos if not leitura.match(c) and c not in proprios]
        self.assertEqual(estranhos, [])

    @unittest.skipUnless(PWSH, "precisa do pwsh")
    def test_diagnostico_termina_mesmo_sem_os_cmdlets_do_windows(self):
        r = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-File", str(PS1)],
                           capture_output=True, text=True, encoding="utf-8", timeout=120,
                           env=dict(os.environ, POWERSHELL_TELEMETRY_OPTOUT="1", API_TOKEN=SECRETO))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        for secao in ("Sistema", "Privilégio", "Recursos", "Pendências", "Serviços parados",
                      "Portas em escuta", "Ferramentas"):
            self.assertIn(f"## {secao}", r.stdout)
        self.assertNotIn(SECRETO, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
