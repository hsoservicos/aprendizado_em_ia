# PowerShell

## Qual está rodando

| Nome | Executável | Situação em 01/01/2027 |
|------|-----------|------------------------|
| Windows PowerShell 5.1 | `powershell.exe` | Vem no Windows; segue o suporte do sistema |
| PowerShell 7 | `pwsh.exe` | 7.6 é a linha LTS; 7.4 e 7.5 saíram de suporte |

```powershell
$PSVersionTable.PSVersion
$PSVersionTable.PSEdition
Get-ExecutionPolicy -List
```

Para script que precisa rodar em qualquer máquina, escreva compatível com 5.1: sem operador ternário, `??`, `&&` e `||`.

## Codificação: a armadilha

| Ação | 5.1 | 7 |
|------|-----|---|
| `>`, `Out-File` | UTF-16LE | UTF-8 sem BOM |
| `Set-Content` em arquivo novo | ANSI | UTF-8 sem BOM |
| `-Encoding UTF8` | UTF-8 **com** BOM | UTF-8 sem BOM |
| Ler script sem BOM | como ANSI | como UTF-8 |

Script `.ps1` com acento precisa de **BOM**. Não regrave fonte Pascal ou `.dfm` por redirecionamento: a codificação muda e os acentos se corrompem.

## Erros

```powershell
$ErrorActionPreference = 'Stop'
try {
    Copy-Item -LiteralPath '.\origem.txt' -Destination '.\destino.txt'
}
catch {
    Write-Error "cópia falhou: $($_.Exception.Message)"
}

git status
if ($LASTEXITCODE -ne 0) { throw "git saiu com código $LASTEXITCODE" }
```

`try/catch` não captura falha de programa nativo.

## Script que altera: com simulação

```powershell
[CmdletBinding(SupportsShouldProcess, ConfirmImpact = 'High')]
param(
    [Parameter(Mandatory)]
    [string] $Pasta
)

$ErrorActionPreference = 'Stop'
$alvo = (Resolve-Path -LiteralPath $Pasta).Path
if ($PSCmdlet.ShouldProcess($alvo, 'apagar a pasta')) {
    Remove-Item -LiteralPath $alvo -Recurse
}
```

Rode primeiro com `-WhatIf`.

## Elevação

Abra um terminal elevado só para o comando que precisa e feche. O Windows 11 24H2 ou posterior tem o `sudo` do Windows, desligado por padrão; se for ligar, mantenha o modo de nova janela, que é o mais seguro.
