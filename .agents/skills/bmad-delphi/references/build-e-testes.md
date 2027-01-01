# Build, testes e qualidade

## Linha de comando (Windows)

2007 ou superior:

```bat
call "C:\Program Files (x86)\Embarcadero\Studio\23.0\bin\rsvars.bat"
msbuild MeuProjeto.dproj /t:Build /p:Config=Release /p:Platform=Win32
```

Delphi 7, lendo o `.cfg` ao lado do `.dpr`:

```bat
dcc32 -B -Q MeuProjeto.dpr
```

- Nem toda edição inclui o compilador de linha de comando; rode `dcc32` sem parâmetros para confirmar.
- Caminhos de componentes podem estar só no registro da IDE. Registre-os no `.cfg` ou no `.dproj` para o build ser reproduzível.

## Sem compilador Delphi (Linux, CI genérico)

Dá para: ler e revisar código, conferir codificação, cruzar formulário e unit, e compilar com Free Pascal apenas units de linguagem pura. **Não** dá para afirmar que o projeto compila. Entregue os comandos para rodar no Windows.

## Testes

| Versão | Ferramenta |
|--------|-----------|
| Delphi 7 | DUnit (instalação à parte) |
| 2005 a XE7 | DUnit |
| XE8+ | DUnitX (integrado) ou DUnit |

Teste regra de negócio em units sem `Vcl.*` e `FMX.*`. Em projeto legado, escreva primeiro testes de caracterização.

## Vazamentos

Delphi 2006+: `ReportMemoryLeaksOnShutdown := True;` no `.dpr`, em build de depuração. Delphi 7: instale o FastMM como primeira unit do `.dpr`.

## Análise estática e CI

- Dicas e avisos do compilador: trate os novos como falha.
- Ferramentas: DelphiLint/SonarDelphi, TMS FixInsight, Pascal Analyzer.
- CI exige um agente Windows com Delphi licenciado. Os projetos [Continuous-Delphi](https://github.com/continuous-delphi) oferecem scripts de MSBuild.
