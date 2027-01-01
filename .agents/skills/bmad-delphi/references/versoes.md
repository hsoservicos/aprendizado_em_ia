# Versões do Delphi: identificação e capacidades

Os recursos **de linguagem** por versão estão na skill `bmad-objectpascal`, `references/linguagem-por-versao.md`.

## Identificar a versão

| Produto | `CompilerVersion` | Pasta `Studio\N.0` | Projeto | Plataformas e marcos |
|---------|------------------|--------------------|---------|----------------------|
| Delphi 7 | 15.0 | `Borland\Delphi7` | `.dpr` + `.dof`/`.cfg` | Win32, ANSI, temas XP, Indy 9 |
| 2005 / 2006 | 17.0 / 18.0 | BDS 3.0 / 4.0 | `.bdsproj` | Win32 e .NET |
| 2007 | 18.5 | BDS 5.0 | `.dproj` | MSBuild, `MainFormOnTaskbar` |
| 2009 / 2010 | 20.0 / 21.0 | BDS 6.0 / 7.0 | `.dproj` | Unicode |
| XE | 22.0 | 8.0 | `.dproj` | — |
| XE2 | 23.0 | 9.0 | `.dproj` | Win64, macOS, **FMX**, VCL Styles, LiveBindings |
| XE3 | 24.0 | 10.0 | `.dproj` | — |
| XE4 | 25.0 | 11.0 | `.dproj` | iOS |
| XE5 | 26.0 | 12.0 | `.dproj` | Android, FireDAC incluído, componentes REST |
| XE6 / XE7 / XE8 | 27.0 / 28.0 / 29.0 | 14.0 / 15.0 / 16.0 | `.dproj` | XE8: iOS 64, `THTTPClient`, DUnitX na IDE |
| 10 Seattle | 30.0 | 17.0 | `.dproj` | — |
| 10.1 Berlin | 31.0 | 18.0 | `.dproj` | — |
| 10.2 Tokyo | 32.0 | 19.0 | `.dproj` | Linux 64 (servidor) |
| 10.3 Rio | 33.0 | 20.0 | `.dproj` | Per-Monitor V2 na VCL |
| 10.4 Sydney | 34.0 | 21.0 | `.dproj` | Gerenciamento de memória unificado |
| 11 Alexandria | 35.0 | 22.0 | `.dproj` | macOS ARM 64 |
| 12 Athens | 36.0 | 23.0 | `.dproj` | Skia |
| 13 Florence | 37.0 | 37.0 | `.dproj` | 13.1: Windows Arm64EC. 13.2: compilador LLVM para Linux 64 |

A versão mais recente é a **13.2 Florence** (setembro de 2026).

## Sinais no repositório, do mais confiável ao menos

1. Pipeline de CI, script de build ou `rsvars.bat` citado: mostra o compilador realmente usado.
2. Documentação do projeto ou sufixo de pacotes (`70` = Delphi 7, `170` = XE3, `290` = 12, `370` = 13).
3. Extensão do arquivo de projeto (tabela acima).
4. `<ProjectVersion>` do `.dproj`: é só um indício, porque a IDE o atualiza ao abrir o projeto.
5. Recursos de linguagem usados no código: dão a versão **mínima**, não a versão usada.

## Mudanças do 13.x a conferir em migração

- Parâmetro genérico restrito não aceita mais `TObject`/`IInterface` sem conversão (`E2010`).
- 13.2 no Android exige API mínima 24.
- O compilador Linux 64 do 13.2 exige glibc 2.31 ou superior e edição Enterprise ou Architect.

Fontes: [Compiler Versions](https://docwiki.embarcadero.com/RADStudio/en/Compiler_Versions), [13.2 Florence](https://blogs.embarcadero.com/rad-studio-13-2-florence-is-here/), [13.2 e Linux](https://holgerscode.com/blog/delphi-13-2-linux), [recursos por versão](https://delphidabbler.com/notes/version-features).
