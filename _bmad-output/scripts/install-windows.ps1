<#
.SYNOPSIS
    Prepara a máquina Windows para usar esta base.
.DESCRIPTION
    Instala o que faltar pelo winget, depois de mostrar a lista e pedir confirmação.
    NÃO instala a base no projeto: isso é feito pelo adotar-base.py.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File install-windows.ps1 -Simular
#>
[CmdletBinding()]
param(
    [ValidateSet('claude', 'opencode', 'todos')]
    [string]$Agente = 'claude',
    [switch]$Simular
)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }

$componentes = @(
    @{ Nome = 'git'; Id = 'Git.Git' }
    @{ Nome = 'python'; Id = 'Python.Python.3.13' }
    @{ Nome = 'node'; Id = 'OpenJS.NodeJS.LTS' }
    @{ Nome = 'uv'; Id = 'astral-sh.uv' }
    @{ Nome = 'rg'; Id = 'BurntSushi.ripgrep.MSVC' }
    @{ Nome = 'gh'; Id = 'GitHub.cli' }
)
$agentes = @(
    @{ Nome = 'claude'; Pacote = '@anthropic-ai/claude-code' }
    @{ Nome = 'opencode'; Pacote = '@opencode/cli' }
) | Where-Object { $Agente -eq 'todos' -or $Agente -eq $_.Nome }

function Test-Comando([string]$Nome) {
    if (-not (Get-Command $Nome -ErrorAction SilentlyContinue)) { return $false }
    if ($Nome -ne 'python') { return $true }
    # o Windows traz um atalho "python" que só abre a loja
    try { & python -c 'import sys' 2>$null; return $LASTEXITCODE -eq 0 } catch { return $false }
}

$faltam = @()
foreach ($c in $componentes) {
    if (Test-Comando $c.Nome) { Write-Output "ok: $($c.Nome)" }
    else {
        Write-Output "falta: $($c.Nome) -> winget install --id $($c.Id) -e"
        $faltam += $c
    }
}
$faltamAgentes = @()
foreach ($a in $agentes) {
    if (Test-Comando $a.Nome) { Write-Output "ok: $($a.Nome)" }
    else {
        Write-Output "falta: $($a.Nome) -> npm install -g $($a.Pacote)"
        $faltamAgentes += $a
    }
}

function Show-ProximosPassos {
    Write-Output ''
    Write-Output 'RTK é opcional; instale pelo projeto oficial: https://github.com/rtk-ai/rtk'
    Write-Output 'Próximo passo, para levar a base ao seu projeto:'
    Write-Output "  python $PSScriptRoot\adotar-base.py C:\caminho\do\projeto --agente $Agente"
}

if (-not $faltam -and -not $faltamAgentes) {
    Write-Output ''
    Write-Output 'Nada a instalar.'
    Show-ProximosPassos
    exit 0
}
if ($Simular) {
    Write-Output ''
    Write-Output 'Simulação: nada foi executado.'
    Show-ProximosPassos
    exit 0
}
if ((Read-Host 'Executar estes comandos? (s/N)') -notmatch '^[sS]$') {
    Write-Output 'Nada foi executado.'
    exit 0
}
if ($faltam -and -not (Get-Command winget -ErrorAction SilentlyContinue)) {
    Write-Output 'O winget não foi encontrado. Instale o "Instalador de Aplicativo" pela Microsoft Store e rode de novo.'
    exit 1
}
foreach ($c in $faltam) {
    winget install --id $c.Id -e --source winget
    if ($LASTEXITCODE -ne 0) { Write-Output "falhou: $($c.Nome)"; exit 1 }
}
# o PATH do que acabou de ser instalado
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
foreach ($a in $faltamAgentes) {
    npm install -g $a.Pacote
    if ($LASTEXITCODE -ne 0) { Write-Output "falhou: $($a.Nome)"; exit 1 }
}
Write-Output ''
Write-Output 'Pronto. Abra um terminal novo para atualizar o PATH.'
Show-ProximosPassos
