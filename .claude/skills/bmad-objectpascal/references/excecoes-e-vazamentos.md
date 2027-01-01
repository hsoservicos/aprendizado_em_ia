# Controle de exceções, falhas e vazamentos

Vale para todo desenvolvimento e manutenção. O desenho entra no início do trabalho; a verificação é condição de entrega.

## 1. Política de exceções

Defina e registre, por projeto (em `docs/`), antes de codificar:

| Decisão | Padrão |
|---------|--------|
| Onde lançar | Onde a regra é violada |
| Onde capturar | Só onde dá para **tratar**, **acrescentar contexto** ou nas **fronteiras** |
| Hierarquia | Uma classe base por domínio (`EPedido`), com filhas por causa tratável |
| Texto para o usuário | Claro e sem detalhe interno; o detalhe vai para o log |
| Registro | Classe, mensagem, contexto (quem, o quê, identificadores), pilha, *thread* |

### Fronteiras: onde nada pode escapar

| Fronteira | Tratamento |
|-----------|-----------|
| Programa de console, serviço | `try ... except` no programa principal; registra e define `ExitCode` |
| Interface VCL/FMX | `Application.OnException`, para o que ninguém tratou |
| `TThread.Execute`, tarefa | Captura, registra e entrega ao chamador |
| *Handler* HTTP | Converte em status e corpo genérico |
| Função exportada de DLL, retorno de API do sistema | Converte em código de erro |
| Consumidor de fila | Captura por item; um item ruim não para o consumidor |

### Proibido

- `except` vazio ou que só engole.
- `except on E: Exception` no meio do código sem relançar.
- Exceção para fluxo normal (use `TryStrToInt` e similares).
- `raise E;` para relançar (use `raise;`).
- `Halt` fora do programa principal: pula `finally` e deixa memória sem liberar.

## 2. Posse de recursos

Quem cria libera, no mesmo método ou em um dono declarado.

| Recurso | Garantia |
|---------|----------|
| Objeto | `Create` antes do `try`, `Free` no `finally` |
| Vários | `nil` em todos antes do `try`; libere em ordem inversa |
| Componente com `Owner` | O dono libera; não libere duas vezes |
| Interface | Contagem de referência; não misture com referência de objeto |
| Referências cruzadas | Um dos lados fraco: `[weak]` (Delphi 10.1+) ou ponteiro sem contagem, como abaixo |
| Lista de objetos | `TObjectList<T>` com `OwnsObjects` |
| Arquivo, *socket*, *handle*, GDI | `finally` com a função de fechamento correspondente |
| Transação | `Commit` no sucesso; `Rollback` e `raise` na falha |
| Trava | `Enter; try ... finally Leave; end` |
| *Thread* | `WaitFor` antes de liberar o que ela usa |
| `threadvar` gerenciada | Zere antes de a *thread* terminar |
| Método anônimo (Delphi) | Não capture a própria interface que o guarda: forma ciclo |

## 3. Exemplo

Compila e roda no FPC 3.2.2 sem vazamento. Sem a referência fraca em `TFilho`, o `heaptrc` acusa os dois objetos.

```pascal
program Falhas;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils, Classes;

type
   EImportacao = class(Exception)
   private
      FLinha: Integer;
   public
      constructor CreateDaLinha(ALinha: Integer; AOrigem: Exception);
      property Linha: Integer read FLinha;
   end;

   IPai = interface
      ['{8F0B7C14-3A55-4E0E-9C1B-7D2E4A6F9B01}']
      function Nome: string;
   end;

   IFilho = interface
      ['{8F0B7C14-3A55-4E0E-9C1B-7D2E4A6F9B02}']
      function NomeDoPai: string;
   end;

   TFilho = class(TInterfacedObject, IFilho)
   private
      FPai: Pointer; // referência fraca: o pai é quem mantém o filho vivo
   public
      constructor Create(const APai: IPai);
      function NomeDoPai: string;
   end;

   TPai = class(TInterfacedObject, IPai)
   private
      FFilho: IFilho;
   public
      function Nome: string;
      procedure Adota;
   end;

constructor EImportacao.CreateDaLinha(ALinha: Integer; AOrigem: Exception);
begin
   // acrescenta contexto e preserva a causa
   inherited CreateFmt('linha %d: %s: %s', [ALinha, AOrigem.ClassName, AOrigem.Message]);
   FLinha := ALinha;
end;

constructor TFilho.Create(const APai: IPai);
begin
   inherited Create;
   FPai := Pointer(APai);
end;

function TFilho.NomeDoPai: string;
begin
   Result := IPai(FPai).Nome;
end;

function TPai.Nome: string;
begin
   Result := 'pai';
end;

procedure TPai.Adota;
begin
   FFilho := TFilho.Create(Self);
end;

function Somar(ATexto: TStrings): Integer;
var
   I: Integer;
begin
   Result := 0;
   for I := 0 to ATexto.Count - 1 do
      try
         Inc(Result, StrToInt(ATexto[I]));
      except
         on E: EConvertError do
            raise EImportacao.CreateDaLinha(I + 1, E);
      end;
end;

// Fronteira: nada escapa; o detalhe vai para o log e o chamador recebe um código.
function Importar(const AConteudo: string): Integer;
var
   Entrada, Copia: TStringList;
begin
   Result := 0;
   try
      Entrada := nil;
      Copia := nil;
      try
         Entrada := TStringList.Create;
         Copia := TStringList.Create;
         Entrada.CommaText := AConteudo;
         Copia.Assign(Entrada);
         Somar(Copia);
      finally
         Copia.Free;
         Entrada.Free;
      end;
   except
      on E: EImportacao do
      begin
         Writeln(ErrOutput, 'importação recusada: ', E.Message);
         Result := 2;
      end;
      on E: Exception do
      begin
         Writeln(ErrOutput, 'falha inesperada: ', E.ClassName, ': ', E.Message);
         Result := 1;
      end;
   end;
end;

procedure Confere(ACondicao: Boolean; const ACaso: string);
begin
   if not ACondicao then
   begin
      Writeln('falhou: ', ACaso);
      ExitCode := 1;
   end;
end;

procedure Testar;
var
   Pai: TPai;
   Referencia: IPai;
begin
   Confere(Importar('1,2,3') = 0, 'importação válida');
   Confere(Importar('1,x,3') = 2, 'erro com contexto');

   Pai := TPai.Create;
   Referencia := Pai;
   Pai.Adota;
   Confere(Pai.FFilho.NomeDoPai = 'pai', 'referência fraca');
end;

begin
   Testar;
   if ExitCode = 0 then
      Writeln('ok');
end.
```

## 4. Procedimento de verificação

| Etapa | O que fazer |
|-------|-------------|
| 1. Durante o desenvolvimento | Verificação de vazamento ligada em toda compilação de depuração |
| 2. Testes | Exercite o caminho de sucesso **e o de falha**: vazamento costuma estar no erro |
| 3. Repetição | Execute a operação muitas vezes e observe memória, *handles* e conexões |
| 4. Entrega | Zero vazamento novo; o que já existia fica listado |

| Alvo | Ferramenta |
|------|-----------|
| FPC | `-gh -gl` (`heaptrc`); acrescente `-Cr -Co -Ct` para faixa, estouro e pilha |
| Delphi | `ReportMemoryLeaksOnShutdown := True` (2006+); FastMM em modo de depuração para pilhas (ver `bmad-delphi`) |
| *Handles* e GDI no Windows | Contagem no Gerenciador de Tarefas antes e depois, ou Deleaker (pago) |
| Arquivos e *sockets* no Linux | `ls /proc/<pid>/fd` antes e depois |

O `heaptrc` não imprime nada quando não há vazamento em algumas versões: confirme que ele está ativo provocando um de propósito. Para receber o relatório completo, mesmo sem vazamento, rode com `HEAPTRC="log=heap.trc"` (conferido no FPC 3.2.2).

Testes automatizados devem falhar quando houver vazamento, não apenas mostrar o relatório (`_bmad-output/scripts/check-pascal-examples.sh` é um exemplo).

## 5. Registro de falha

Para cada defeito relevante, em `docs/falhas/AAAA-MM-DD-titulo.md`:

```text
Sintoma:        o que foi visto, quando, em que versão e ambiente
Como reproduzir:
Causa raiz:
Correção:
Teste que impede a volta:
Aprendizado:    o que mudar no modo de trabalhar
```
