# Rede, firewall e acesso remoto

## Ler

```powershell
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction
Get-NetFirewallRule -Enabled True -Direction Inbound | Select-Object DisplayName, Action, Profile
Get-NetTCPConnection -State Listen
```

## Liberar uma porta (elevado)

Restrinja perfil e origem:

```powershell
New-NetFirewallRule -DisplayName 'MeuServico 9000' -Direction Inbound -Protocol TCP -LocalPort 9000 -Action Allow -Profile Domain,Private -RemoteAddress LocalSubnet -WhatIf
```

Confira a simulação, aplique sem `-WhatIf` e registre como remover (`Remove-NetFirewallRule -DisplayName 'MeuServico 9000'`).

## Não perder o acesso

Em sessão remota, não altere a regra do RDP, o adaptador de rede nem o endereço sem outro caminho de entrada (console da máquina ou do hipervisor). Mudança de rede pode derrubar a sessão no meio do comando.

Nunca desative o firewall ou o Defender para testar. Crie a regra específica.
