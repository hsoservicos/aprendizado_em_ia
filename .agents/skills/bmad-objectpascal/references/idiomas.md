# Idiomas da linguagem

Os programas completos abaixo compilam no Free Pascal 3.2 em modo Delphi e usam só recursos presentes no Delphi 2009 ou superior. Confira com `_bmad-output/scripts/check-pascal-examples.sh`.

## Propriedade de objetos

O `Create` fica antes do `try`: se o construtor falhar, o Delphi já destrói o objeto parcial e não há o que liberar. Com vários objetos, um único `try` exige todos inicializados com `nil`.

```pascal
program Propriedade;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils, Classes;

procedure CopiarLinhas;
var
   Origem, Destino: TStringList;
   I: Integer;
begin
   Origem := nil;
   Destino := nil;
   try
      Origem := TStringList.Create;
      Destino := TStringList.Create;
      Origem.Add('um');
      Origem.Add('dois');
      for I := 0 to Origem.Count - 1 do
         Destino.Add(UpperCase(Origem[I]));
      Writeln(Destino.CommaText);
   finally
      Destino.Free;
      Origem.Free;
   end;
end;

begin
   CopiarLinhas;
end.
```

Coleções de objetos: `TObjectList<T>.Create(True)` libera os itens; `TList<T>` não libera.

## Interfaces e contagem de referência

`TInterfacedObject` se destrói quando a última referência de **interface** some. Guardar também uma referência de objeto gera ponteiro solto ou dupla liberação.

```pascal
program Interfaces;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils;

type
   IRelogio = interface
      ['{7C1A2B64-3E0B-4B8E-9B0B-2F6F2D9A1C11}']
      function Agora: TDateTime;
   end;

   TRelogioFixo = class(TInterfacedObject, IRelogio)
   private
      FValor: TDateTime;
   public
      constructor Create(AValor: TDateTime);
      destructor Destroy; override;
      function Agora: TDateTime;
   end;

constructor TRelogioFixo.Create(AValor: TDateTime);
begin
   inherited Create;
   FValor := AValor;
end;

destructor TRelogioFixo.Destroy;
begin
   Writeln('liberado');
   inherited;
end;

function TRelogioFixo.Agora: TDateTime;
begin
   Result := FValor;
end;

procedure Usar;
var
   Relogio: IRelogio;  // tipo interface, nunca TRelogioFixo
begin
   Relogio := TRelogioFixo.Create(EncodeDate(2027, 1, 1));
   Writeln(FormatDateTime('yyyy"-"mm"-"dd', Relogio.Agora));
end;

begin
   Usar;
end.
```

Para quebrar ciclos entre interfaces, use `[weak]` (10.1+ no desktop) ou um ponteiro não contado documentado. O GUID é obrigatório para `Supports` e `as`.

## Exceções

- Capture a classe específica. Nunca escreva `except end`.
- `raise;` mantém a pilha e a classe originais; `raise E;` causa dupla liberação.
- `finally` libera; `except` trata. Não use `except` para liberar.
- `Exit` e `Break` dentro de `finally` não são permitidos.

```pascal
program Excecoes;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils;

type
   ESaldoInsuficiente = class(Exception);

procedure Debitar(var ASaldo: Currency; AValor: Currency);
begin
   if AValor > ASaldo then
      raise ESaldoInsuficiente.CreateFmt('saldo insuficiente para %s', [CurrToStr(AValor)]);
   ASaldo := ASaldo - AValor;
end;

var
   Saldo: Currency;
begin
   Saldo := 10;
   try
      Debitar(Saldo, 50);
   except
      on E: ESaldoInsuficiente do
         Writeln(E.Message);
   end;
end.
```

Use `Currency` ou BCD para dinheiro, nunca `Double`.

## Genéricos

```pascal
program Genericos;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils, Generics.Collections;

var
   Estoque: TDictionary<string, Integer>;
   Quantidade: Integer;
begin
   Estoque := TDictionary<string, Integer>.Create;
   try
      Estoque.AddOrSetValue('caneta', 3);
      if Estoque.TryGetValue('caneta', Quantidade) then
         Writeln(Quantidade);
   finally
      Estoque.Free;
   end;
end.
```

## Strings

- Índice de `string` começa em 1. Os métodos de `TStringHelper` (`IndexOf`, `Substring`) começam em 0. Não misture as duas convenções na mesma expressão.
- No Delphi 2009+, `Char` tem 2 bytes. Em `Move`, `FillChar` e streams, o tamanho é `Length(S) * SizeOf(Char)`.
- Converta para bytes com `TEncoding`, declarando a codificação.
- Em conjunto de caracteres, use `CharInSet(C, ['0'..'9'])`.

## Concorrência

- `TThread` com `FreeOnTerminate = True` não permite guardar a referência depois de iniciar.
- Acesso à interface gráfica só pela thread principal (`Synchronize` ou `Queue`).
- Proteja estado compartilhado com `TCriticalSection` ou `TMonitor` (2009+) dentro de `try ... finally`.

Padrões completos, com exemplos: `concorrencia.md`.
