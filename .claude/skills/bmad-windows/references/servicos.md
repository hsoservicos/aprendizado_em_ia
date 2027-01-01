# Serviços

## Ler

```powershell
Get-Service -Name 'MeuServico'
Get-CimInstance Win32_Service -Filter "Name='MeuServico'" | Select-Object Name, State, StartMode, StartName, PathName
sc.exe qc MeuServico
sc.exe queryex MeuServico
```

Escreva **`sc.exe`**: no Windows PowerShell 5.1, `sc` é apelido de `Set-Content` e grava um arquivo.

## Alterar (elevado)

```powershell
Restart-Service -Name 'MeuServico' -WhatIf
Restart-Service -Name 'MeuServico'
Get-Service -Name 'MeuServico'
Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Service Control Manager'; StartTime = (Get-Date).AddMinutes(-5) }
```

- Veja os dependentes (`Get-Service -Name 'MeuServico' -DependentServices`): eles também param.
- Antes de mudar, anote `StartMode`, `StartName` e `PathName` para voltar.

## Serviço do projeto

- Conta própria ou virtual (`NT SERVICE\MeuServico`), nunca `LocalSystem` sem motivo.
- Caminho do executável **entre aspas**; caminho com espaço sem aspas permite elevação de privilégio.
- A pasta do executável não pode ser gravável por usuário comum.

Para serviços em Object Pascal, use `bmad-pascal-services`, `references/implantacao.md`.
