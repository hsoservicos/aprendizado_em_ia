# Programas e atualizações

O `winget` vem no App Installer (Windows 10 1809 ou posterior, Windows 11, Server 2025).

## Consultar

```powershell
winget --info
winget search Lazarus
winget show --id Git.Git --exact
winget list
winget upgrade
```

Confira o editor, a origem e a URL do instalador em `winget show` antes de instalar.

## Instalar ou atualizar (um de cada vez)

```powershell
winget install --id Git.Git --exact
winget upgrade --id Git.Git --exact
```

- Não há `-WhatIf`. Registre o estado antes: `winget export -o pacotes.json`.
- Aceitar termos (`--accept-package-agreements`) é decisão da pessoa.
- Terminal já elevado não mostra o aviso do UAC: só instale o que foi conferido.
- `winget upgrade --all` mexe em tudo, inclusive no que o projeto fixa. Não use em máquina de *build*; use `winget pin` para travar versão.
- Instalador pode exigir reinício: avise e deixe a pessoa escolher a hora.

## Recursos do Windows (elevado)

```powershell
Get-WindowsOptionalFeature -Online -FeatureName 'TelnetClient'
```

Em Windows Server, consulte com `Get-WindowsFeature` antes de `Install-WindowsFeature`.

## Ciclo de vida

O Windows 10 saiu de suporte em 14/10/2025; o programa ESU para consumidores vai até 12/10/2027. O Windows 11 atual é o 26H2. Em legado no Windows 10, registre o risco no perfil do projeto.
