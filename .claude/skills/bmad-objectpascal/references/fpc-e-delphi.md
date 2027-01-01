# Free Pascal e Delphi

`{$MODE DELPHI}` aproxima os dialetos, mas não os torna iguais. Referência para FPC 3.2.x.

| Assunto | Delphi atual | FPC 3.2.x |
|---------|--------------|-----------|
| `string` em modo Delphi | UTF-16 (`UnicodeString`) | `AnsiString`; `{$MODE DELPHIUNICODE}` muda para UTF-16 |
| `SizeOf(Char)` | 2 | 1 em `{$MODE DELPHI}` |
| Nome de unit | `System.SysUtils` | `SysUtils` |
| Métodos anônimos e `reference to` | Sim (2009+) | Não na 3.2; só no compilador de desenvolvimento |
| Variável inline no bloco | Sim (10.3+) | Não |
| Genéricos | `TList<T>` | `TList<T>` em modo Delphi; `specialize` em `{$MODE OBJFPC}` |
| Interface gráfica | VCL e FMX | LCL (Lazarus), arquivos `.lfm` |
| `CompilerVersion` | Definido | Use `{$IFDEF FPC}` e `FPC_FULLVERSION` |

## Programa que compila nos dois

```pascal
program Portavel;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   {$IFDEF FPC}
   SysUtils;
   {$ELSE}
   System.SysUtils;
   {$ENDIF}

var
   Texto: string;
begin
   Texto := 'abc';
   Writeln('caracteres: ', Length(Texto));
   Writeln('bytes: ', Length(Texto) * SizeOf(Char));
end.
```

No FPC 3.2 em modo Delphi, o programa informa 3 bytes; no Delphi 2009+, informa 6. Essa é a diferença que quebra gravação binária e chamadas de DLL ao portar código.

## Regras

1. Isole o que difere em uma única unit de compatibilidade; não espalhe `{$IFDEF}`.
2. Não afirme que um código compila no Delphi porque compilou no FPC. Diga qual dos dois foi testado.
3. Para portar para FPC 3.2, troque métodos anônimos por método de objeto (`procedure of object`) e declare variáveis na seção `var`.

Fontes: [anúncio de métodos anônimos no FPC](https://www.mail-archive.com/fpc-pascal@lists.freepascal.org/msg55355.html), [artigo de Michaël Van Canneyt](https://www.freepascal.org/~michael/articles/anonymous/anonymous.pdf).
