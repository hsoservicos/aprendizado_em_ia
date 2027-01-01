# Linguagem por versão

Não use um recurso acima da versão alvo do projeto.

## Delphi

| Produto | `CompilerVersion` | `VERxxx` | Recursos de linguagem e RTL que chegaram |
|---------|------------------|----------|------------------------------------------|
| Delphi 7 | 15.0 | `VER150` | Base: interfaces, overload, parâmetros default, arrays dinâmicos, `TFormatSettings` |
| 2005 | 17.0 | `VER170` | `for..in`, `inline`, `strict private`/`protected`, tipos aninhados |
| 2006 | 18.0 | `VER180` | Métodos em `record`, sobrecarga de operadores, `class var`, `sealed`, `final`, FastMM |
| 2007 | 18.5 | `VER185` e `VER180` | MSBuild, `TBytes` |
| 2009 | 20.0 | `VER200` | **`string` passa a ser Unicode**, genéricos, métodos anônimos, `Exit(Valor)`, enums com escopo, `TEncoding`, `TStringBuilder` |
| 2010 | 21.0 | `VER210` | Atributos, `class constructor`, RTTI estendida, `IOUtils`, carga tardia (`delayed`) |
| XE | 22.0 | `VER220` | Expressões regulares |
| XE2 | 23.0 | `VER230` | Nomes de unit com escopo (`System.SysUtils`), Win64 |
| XE3 | 24.0 | `VER240` | Helpers de record para tipos nativos, funções atômicas |
| XE4 a XE6 | 25.0 a 27.0 | `VER250` a `VER270` | `{$ENDIF}` fechando `{$IF}` (XE4), `System.JSON` (XE6) |
| XE7 | 28.0 | `VER280` | Concatenação, `Insert` e `Delete` em arrays dinâmicos, `System.Threading` |
| XE8 | 29.0 | `VER290` | `System.Hash`, `System.Net.HttpClient` |
| 10 a 10.2 | 30.0 a 32.0 | `VER300` a `VER320` | Compilador Linux de servidor (10.2) |
| 10.3 Rio | 33.0 | `VER330` | Variáveis inline com inferência de tipo |
| 10.4 Sydney | 34.0 | `VER340` | Records gerenciados customizados; ARC de objetos removido no mobile |
| 11 Alexandria | 35.0 | `VER350` | Literais binários (`%1010`), separador de dígitos (`1_000_000`) |
| 12 Athens | 36.0 | `VER360` | Strings multilinha (`'''`) |
| 13 Florence | 37.0 | `VER370` | Expressão `if`, `NameOf`, `is not`, `not in`, `noreturn`, `{$PUSHOPT}`/`{$POPOPT}` |

O 13.2 deixou de converter `TObject`/`IInterface` implicitamente para um parâmetro genérico restrito (`T: class` ou interface): o código passa a falhar com `E2010` e precisa de conversão explícita.

## Diretivas condicionais que compilam do Delphi 7 ao 13

Antes do XE4, um bloco `{$IF}` só fecha com `{$IFEND}`. Em código que precisa compilar em versões antigas, use sempre `{$IFEND}`.

```pascal
{$IFNDEF FPC}
   {$IF CompilerVersion >= 20.0}
      {$DEFINE DELPHI_UNICODE}
   {$IFEND}
{$ENDIF}
```

O Free Pascal não define `CompilerVersion` como o Delphi; por isso o teste fica dentro de `{$IFNDEF FPC}`. Prefira testar o recurso disponível (`{$IF CompilerVersion >= 35.0}`) a listar símbolos `VERxxx`.

## Free Pascal

A versão estável atual é a 3.2.4; o Lazarus atual é o 4.8. Muitas distribuições Linux ainda entregam a 3.2.2. Confirme com `fpc -iV`.

Fontes: [Compiler Versions](https://docwiki.embarcadero.com/RADStudio/en/Compiler_Versions), [recursos por versão](https://delphidabbler.com/notes/version-features), [RAD Studio 13](https://blogs.embarcadero.com/rad-studio-13-every-new-and-enhanced-feature/), [13.2](https://blogs.embarcadero.com/rad-studio-13-2-florence-is-here/).
