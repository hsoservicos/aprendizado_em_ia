# Arquivos, permissões e registro

## Apagar: liste, simule, só então apague

```powershell
$alvo = (Resolve-Path -LiteralPath '.\pasta-temporaria').Path
$alvo
Get-ChildItem -LiteralPath $alvo -Recurse -Force | Measure-Object
Remove-Item -LiteralPath $alvo -Recurse -WhatIf
```

Depois de a pessoa confirmar:

```powershell
Remove-Item -LiteralPath $alvo -Recurse
```

Use `-LiteralPath`. Nunca apague a partir de variável não conferida. `Remove-Item` não passa pela Lixeira.

## Espelhar pastas

`robocopy /MIR` **apaga** no destino o que não existe na origem. Liste antes com `/L`:

```powershell
robocopy .\origem .\destino /MIR /L
```

## Cópia antes de editar

```powershell
$carimbo = Get-Date -Format 'yyyyMMdd-HHmmss'
Copy-Item -LiteralPath '.\config.ini' -Destination ".\config.ini.$carimbo.bak"
Get-FileHash -LiteralPath '.\config.ini'
```

## Permissões

```powershell
icacls 'C:\dados\app'
icacls 'C:\dados\app' /save permissoes.acl /t
```

Salve antes de alterar. Não conceda `Everyone:F` nem tome posse (`takeown`) sem saber por que o acesso foi negado.

## Registro

Exporte a chave antes de qualquer alteração e mostre o valor atual:

```powershell
reg.exe export 'HKCU\Software\MinhaEmpresa' chave.reg /y
Get-ItemProperty -Path 'HKCU:\Software\MinhaEmpresa'
```

## Discos

`Format-Volume`, `Clear-Disk` e `diskpart` apagam dados: confirme com `Get-Disk` e `Get-Volume`, mostre à pessoa e exija cópia verificada.
