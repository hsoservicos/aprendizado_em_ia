# Diagnóstico (somente leitura)

## Sistema e recursos

```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version, LastBootUpTime
Get-PSDrive -PSProvider FileSystem
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10 Name, Id, WorkingSet64, CPU
```

## Log de eventos

```powershell
Get-WinEvent -FilterHashtable @{ LogName = 'System'; Level = 1, 2; StartTime = (Get-Date).AddDays(-1) } -MaxEvents 30
Get-WinEvent -FilterHashtable @{ LogName = 'Application'; Level = 2; StartTime = (Get-Date).AddHours(-4) } -MaxEvents 30
```

## Rede e portas

```powershell
Get-NetIPConfiguration
Get-NetTCPConnection -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess
Get-Process -Id 1234
Test-NetConnection -ComputerName 'servidor.exemplo' -Port 443
```

## Arquivo em uso ou processo preso

Identifique o processo e a linha de comando antes de pensar em encerrar:

```powershell
Get-CimInstance Win32_Process -Filter "Name='meuapp.exe'" | Select-Object ProcessId, CommandLine
```

Logs e linhas de comando podem conter segredos: recorte o necessário e não publique.
