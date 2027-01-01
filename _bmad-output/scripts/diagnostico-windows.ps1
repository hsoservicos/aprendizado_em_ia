# Diagnóstico do terminal Windows. Somente leitura: não pede elevação, não acessa a
# rede, não grava arquivos e não imprime variáveis de ambiente.
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File _bmad-output\scripts\diagnostico-windows.ps1
# Compatível com Windows PowerShell 5.1 e PowerShell 7.

$ErrorActionPreference = 'Stop'

function Secao($Nome) {
    Write-Output ''
    Write-Output "## $Nome"
}

function Tentar([scriptblock]$Consulta) {
    try { & $Consulta }
    catch { Write-Output 'indisponível nesta máquina ou sem permissão' }
}

Write-Output 'Contém dados deste terminal (endereços, portas, serviços): não publique.'

Secao 'Sistema'
Tentar {
    $so = Get-CimInstance Win32_OperatingSystem
    Write-Output "$($so.Caption) versão $($so.Version) $($so.OSArchitecture)"
    Write-Output "ligado desde $($so.LastBootUpTime)"
}
Write-Output "PowerShell $($PSVersionTable.PSVersion) ($($PSVersionTable.PSEdition))"
if (Test-Path Env:SSH_CONNECTION) { Write-Output 'sessão remota por SSH: cuidado com rede, firewall e sshd' }
if (Test-Path Env:WSL_DISTRO_NAME) { Write-Output 'chamado a partir do WSL' }

Secao 'Privilégio'
Tentar {
    $identidade = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = [Security.Principal.WindowsPrincipal]$identidade
    if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        Write-Output 'sessão ELEVADA (administrador): cada comando tem efeito na máquina toda'
    }
    else { Write-Output 'sessão comum, sem elevação' }
}
Tentar { Write-Output "política de execução: $(Get-ExecutionPolicy)" }

Secao 'Recursos'
Tentar {
    Get-PSDrive -PSProvider FileSystem | Where-Object { $_.Free -gt 0 } | ForEach-Object {
        Write-Output ('disco {0}: {1:N1} GB livres' -f $_.Name, ($_.Free / 1GB))
    }
}
Tentar {
    $so = Get-CimInstance Win32_OperatingSystem
    Write-Output ('memória: {0:N1} GB disponíveis de {1:N1} GB' -f ($so.FreePhysicalMemory / 1MB), ($so.TotalVisibleMemorySize / 1MB))
}

Secao 'Pendências'
Tentar {
    $chaves = @(
        'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending',
        'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'
    )
    if (-not (Test-Path 'HKLM:\SOFTWARE')) { throw 'sem registro' }
    if ($chaves | Where-Object { Test-Path $_ }) { Write-Output 'REINÍCIO DO SISTEMA PENDENTE' }
    else { Write-Output 'sem pedido de reinício' }
}
Tentar {
    Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 3 |
        ForEach-Object { Write-Output "atualização $($_.HotFixID) em $($_.InstalledOn)" }
}

Secao 'Serviços parados'
Tentar {
    $parados = Get-CimInstance Win32_Service -Filter "StartMode='Auto' AND State<>'Running'"
    if ($parados) { $parados | ForEach-Object { Write-Output "$($_.Name) ($($_.State))" } }
    else { Write-Output 'nenhum serviço automático parado' }
}

Secao 'Portas em escuta'
Tentar {
    Get-NetTCPConnection -State Listen |
        ForEach-Object { "$($_.LocalAddress):$($_.LocalPort)" } | Sort-Object -Unique
}

Secao 'Ferramentas'
foreach ($ferramenta in 'git', 'gh', 'node', 'python', 'uv', 'rtk', 'winget', 'docker', 'wsl', 'claude', 'opencode', 'lazbuild', 'fpc', 'msbuild', 'dcc32') {
    $achada = Get-Command $ferramenta -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($achada) { Write-Output "${ferramenta}: $($achada.Source)" }
    else { Write-Output "${ferramenta}: ausente do PATH" }
}
Tentar {
    foreach ($pasta in 'C:\lazarus', 'C:\Program Files (x86)\Embarcadero\Studio') {
        if (Test-Path $pasta) { Write-Output "encontrado: $pasta" }
    }
}
exit 0
