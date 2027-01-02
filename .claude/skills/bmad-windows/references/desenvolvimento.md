# Ambiente de desenvolvimento do projeto

## Conferir

```powershell
git --version
node --version
python --version
uv --version
Get-Command lazbuild, msbuild, dcc32 -ErrorAction SilentlyContinue
```

Instalação do ambiente: `_bmad-output\scripts\install-windows.ps1` (mostra o que falta e pede confirmação antes de instalar; `-Simular` não executa). Passo a passo em `_bmad-output/getting-started.md`.

## Git e fins de linha

```powershell
git config --show-origin --get core.autocrlf
git ls-files --eol
```

Em legado, não mude `core.autocrlf` no meio do trabalho: o repositório inteiro aparece alterado. Fixe a regra em `.gitattributes`, em tarefa própria.

## WSL

Windows e WSL são ambientes separados: cada um com suas ferramentas e credenciais. Projeto usado no WSL fica no sistema de arquivos do Linux; em `/mnt/c` é lento e as permissões enganam.

## Lazarus

```powershell
& 'C:\lazarus\lazbuild.exe' --build-mode=Depuracao -B projeto.lpi
```

`C:\lazarus` é o caminho padrão do instalador; confirme. Detalhes em `bmad-objectpascal`, `references/lazarus.md`.

## Delphi

No *RAD Studio Command Prompt*, que já carrega o `rsvars.bat`:

```powershell
msbuild Projeto.dproj /t:Build /p:Config=Release /p:Platform=Win64
```

Detalhes em `bmad-delphi`, `references/build-e-testes.md`.

## Implantação

Nunca implante sem: versão identificada, cópia do que está em produção, plano de volta e verificação de saúde após subir.
