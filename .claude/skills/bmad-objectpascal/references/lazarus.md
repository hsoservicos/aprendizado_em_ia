# Lazarus: a base padrão de desenvolvimento

[Lazarus](https://www.lazarus-ide.org/) com Free Pascal é a base principal para Object Pascal neste projeto.

| Situação | Base |
|----------|------|
| Projeto novo sem definição em contrário | Lazarus + FPC |
| Código existente em Delphi (`.dproj`, `.dof`) | Delphi, a IDE do próprio código |
| Perfil do projeto (`T02`) diz outra coisa | O perfil |
| Requisito que só o Delphi atende (ex.: componente comercial sem versão LCL) | Delphi, com o motivo registrado em `docs/decisoes/` |

Converter um projeto Delphi para Lazarus é uma migração: só com decisão registrada, nunca como efeito de outra tarefa.

## Versões e instalação

Situação em 01/01/2027; confirme no site antes de fixar versão:

| Origem | Lazarus | FPC |
|--------|---------|-----|
| lazarus-ide.org (Windows e Linux) | 4.8 (junho de 2026); 5.0 ainda em RC | 3.2.2 |
| Ubuntu 26.04 (`apt`) | 4.4 | 3.2.2 |

No Linux: pacote oficial do site ou `sudo apt install lazarus`. Instalar exige privilégio: proponha o comando e espere aprovação. Confira com `lazbuild --version` e `fpc -iV`.

## Arquivos do projeto

| Versionar | Não versionar |
|-----------|---------------|
| `.lpr`, `.lpi`, `.lpk`, `.pas`, `.lfm`, recursos | `.lps` (sessão), `lib/`, `backup/`, `.o`, `.ppu`, `.compiled`, o executável |

`.lpi` e `.lfm` são texto: revise o diff antes de confirmar, a IDE regrava mais do que você mudou.

## Compilar pela linha de comando

Todo projeto precisa compilar sem abrir a IDE; é o que permite verificar e automatizar.

```bash
lazbuild projeto.lpi                          # modo padrão
lazbuild --build-mode=Depuracao -B projeto.lpi  # recompila tudo com verificações
lazbuild --get-build-modes projeto.lpi
lazbuild --add-package-link caminho/pacote.lpk  # registra um pacote antes de compilar
```

`--ws=` escolhe o *widgetset* (no Linux o padrão é `gtk2`).

## Modo de depuração obrigatório

Crie no `.lpi` um modo `Depuracao` com `heaptrc` e verificações. Trecho conferido com o `lazbuild` 4.4 (gera `-gh -Cirot`):

```xml
<Item Name="Depuracao">
   <CompilerOptions>
      <Version Value="11"/>
      <Target>
         <Filename Value="projeto"/>
      </Target>
      <CodeGeneration>
         <Checks>
            <IOChecks Value="True"/>
            <RangeChecks Value="True"/>
            <OverflowChecks Value="True"/>
            <StackChecks Value="True"/>
         </Checks>
      </CodeGeneration>
      <Linking>
         <Debugging>
            <UseHeaptrc Value="True"/>
         </Debugging>
      </Linking>
   </CompilerOptions>
</Item>
```

Sem vazamento o `heaptrc` pode não imprimir nada. Rode com `HEAPTRC="log=heap.trc"` para obter o relatório e procure `0 unfreed memory blocks`.

## Indentação na IDE

*Tools > Options > Editor > Tab and Indent*: **Block indent (spaces)** = 3 e **Tabs to spaces** marcado.

## Texto

Na LCL as strings são UTF-8. `Length` conta *bytes*; para contar caracteres use `UTF8Length` (unit `LazUTF8`, pacote `LazUtils`).

## Testes: FPCUnit

Vem com o FPC. Executor de console, que roda sem a IDE:

```pascal
program TestesData;

{$mode objfpc}{$H+}

uses
   SysUtils, fpcunit, testregistry, consoletestrunner;

type
   TTesteData = class(TTestCase)
   published
      procedure DataInvalidaLancaExcecao;
   end;

procedure TTesteData.DataInvalidaLancaExcecao;
var
   Lancou: Boolean;
begin
   Lancou := False;
   try
      EncodeDate(2027, 2, 30);
   except
      on E: EConvertError do
         Lancou := True;
   end;
   AssertTrue('30 de fevereiro deve falhar', Lancou);
end;

var
   Executor: TTestRunner;

begin
   RegisterTest(TTesteData);
   DefaultRunAllTests := True;
   DefaultFormat := fPlain;
   Executor := TTestRunner.Create(nil);
   try
      Executor.Initialize;
      Executor.Run;
   finally
      Executor.Free;
   end;
end.
```
