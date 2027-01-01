# Threads, paralelismo e multiprocessamento

Os três programas compilam e rodam no Free Pascal 3.2.2 em Linux, sem vazamento. No Delphi, os dois primeiros são portáveis por desenho, mas não foram compilados; o terceiro é só FPC. Para PPL, OmniThreadLibrary, VCL, FMX e FireDAC, veja `bmad-delphi`, `references/paralelismo.md`.

## Escolha antes de codificar

| Situação | Caminho | Não faça |
|----------|---------|----------|
| Manter a tela respondendo | Uma *thread* ou tarefa; resultado volta pela fila da principal | `Application.ProcessMessages` em laço |
| Muito cálculo divisível | Divisão por índices, com cerca de uma *thread* por CPU | Uma *thread* por item |
| Muitas esperas de rede ou disco | *Pool* próprio com limite | Ocupar o *pool* global com esperas longas |
| Produção contínua de trabalho | Fila **limitada** e consumidores fixos | Fila sem teto |
| Isolar falha, memória ou DLL de 32 bits | Processos separados | Tudo em um processo só |
| Servidor HTTP | *Threads* do próprio framework | Criar *thread* por requisição |

Meça antes e depois: paralelizar trabalho pequeno costuma ficar mais lento que o laço simples.

## Regras

1. **Dado compartilhado tem trava ou é atômico.** `Inc` em variável comum perde atualizações: em teste com duas *threads*, o total esperado de 400000 chegou a 222303. E acerta às vezes, o que esconde o defeito.
2. **Prefira não compartilhar:** cada *thread* escreve na própria posição e o resultado é juntado no fim.
3. **Ordem única de travas.** Duas travas adquiridas em ordens diferentes travam o programa.
4. **Nada lento dentro da trava**, e sempre `Enter; try ... finally Leave; end`.
5. **Exceção não atravessa *thread*.** Em `TThread`, ela fica em `FatalException` e o programa segue calado. Capture no `Execute` e entregue ao chamador.
6. **Quem cria espera e libera.** `FreeOnTerminate = True` só quando ninguém mais guarda a referência; não chame `WaitFor` depois.
7. **Cancelamento é cooperativo:** verifique `Terminated` ou um sinal entre unidades de trabalho. Não mate *thread*.
8. **Interface gráfica só na principal**, por `TThread.Queue` ou `Synchronize`. Se a principal espera por algo que não processa essa fila (evento, trava, `TTask.Wait`) e a outra chama `Synchronize`, os dois travam.
9. **Console e serviço não têm laço de mensagens:** o que foi enfileirado só roda com `CheckSynchronize` (ou durante `TThread.WaitFor` na principal).
10. **Uma conexão de banco por *thread*.**
11. **`threadvar` com tipo gerenciado não é liberada sozinha:** atribua `''` ou `nil` antes de a *thread* terminar (no FPC, uma `string` assim vazou no teste).
12. No Unix com FPC, `cthreads` é a primeira unit do programa.

## Primitivas

| Necessidade | Delphi | FPC 3.2.2 |
|-------------|--------|-----------|
| Thread | `TThread`, `TTask` (XE7+) | `TThread` |
| Exclusão | `TCriticalSection`, `TMonitor` (2009+) | `TCriticalSection` |
| Muitos leitores | `TMultiReadExclusiveWriteSynchronizer`, `TLightweightMREW` (10.4.1+) | `TMultiReadExclusiveWriteSynchronizer` |
| Sinal | `TEvent`, `TLightweightSemaphore` | `TEvent` |
| Atômico | `AtomicIncrement`, `TInterlocked` | `InterlockedIncrement`, `InterlockedCompareExchange` |
| Fila pronta | `TThreadedQueue<T>` | Monte com trava e evento |
| Laço paralelo | `TParallel.For` (XE7+) | Divisão manual, como abaixo, ou `MTProcs` do Lazarus |

A PPL (`System.Threading`) não vem no FPC 3.2.2. Existe no código de desenvolvimento do FPC (`packages/vcl-compat`); não conte com ela em produção sem testar.

## Laço paralelo com captura de erro

```pascal
program Paralelo;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   {$IFDEF UNIX}cthreads,{$ENDIF}
   SysUtils, Classes, SyncObjs;

type
   ELote = class(Exception);
   TProcessaItem = procedure(AIndice: Integer);

   TLote = class
   private
      FProximo, FTotal, FFalhou: Integer;
      FProcessa: TProcessaItem;
      FTrava: TCriticalSection;
      FErro: string;
      procedure RegistraErro(const AMensagem: string);
   public
      constructor Create(ATotal: Integer; AProcessa: TProcessaItem);
      destructor Destroy; override;
      procedure Trabalha;
      property Erro: string read FErro; // ler só depois de esperar as threads
   end;

   TTrabalhador = class(TThread)
   private
      FLote: TLote;
   protected
      procedure Execute; override;
   public
      constructor Create(ALote: TLote);
   end;

function ProximoIndice(var AContador: Integer): Integer;
begin
   {$IFDEF FPC}
   Result := InterlockedIncrement(AContador) - 1;
   {$ELSE}
   Result := AtomicIncrement(AContador) - 1;
   {$ENDIF}
end;

constructor TLote.Create(ATotal: Integer; AProcessa: TProcessaItem);
begin
   inherited Create;
   FTotal := ATotal;
   FProcessa := AProcessa;
   FTrava := TCriticalSection.Create;
end;

destructor TLote.Destroy;
begin
   FTrava.Free;
   inherited;
end;

procedure TLote.RegistraErro(const AMensagem: string);
begin
   FTrava.Enter;
   try
      if FErro = '' then
         FErro := AMensagem;
      FFalhou := 1; // sinal para os demais pararem
   finally
      FTrava.Leave;
   end;
end;

procedure TLote.Trabalha;
var
   Indice: Integer;
begin
   repeat
      Indice := ProximoIndice(FProximo);
      if (Indice >= FTotal) or (FFalhou <> 0) then
         Break;
      try
         FProcessa(Indice);
      except
         on E: Exception do
            RegistraErro(Format('item %d: %s: %s', [Indice, E.ClassName, E.Message]));
      end;
   until False;
end;

constructor TTrabalhador.Create(ALote: TLote);
begin
   FLote := ALote;
   inherited Create(False);
end;

procedure TTrabalhador.Execute;
begin
   FLote.Trabalha;
end;

procedure ExecutarEmParalelo(ATotal, AThreads: Integer; AProcessa: TProcessaItem);
var
   Lote: TLote;
   Trabalhadores: array of TTrabalhador;
   I: Integer;
begin
   Lote := TLote.Create(ATotal, AProcessa);
   try
      SetLength(Trabalhadores, AThreads);
      for I := 0 to High(Trabalhadores) do
         Trabalhadores[I] := nil;
      try
         for I := 0 to High(Trabalhadores) do
            Trabalhadores[I] := TTrabalhador.Create(Lote);
      finally
         for I := 0 to High(Trabalhadores) do
         begin
            if Trabalhadores[I] <> nil then
               Trabalhadores[I].WaitFor;
            Trabalhadores[I].Free;
         end;
      end;
      if Lote.Erro <> '' then
         raise ELote.Create(Lote.Erro);
   finally
      Lote.Free;
   end;
end;

var
   Quadrados: array[0..999] of Int64;

procedure Calcula(AIndice: Integer);
begin
   Quadrados[AIndice] := Int64(AIndice) * AIndice; // posição própria: sem trava
end;

procedure FalhaNoMeio(AIndice: Integer);
begin
   if AIndice = 50 then
      raise EConvertError.Create('dado inválido');
end;

procedure Confere(ACondicao: Boolean; const ACaso: string);
begin
   if not ACondicao then
   begin
      Writeln('falhou: ', ACaso);
      Halt(1);
   end;
end;

var
   Soma: Int64;
   I: Integer;
   Capturou: Boolean;
begin
   ExecutarEmParalelo(Length(Quadrados), 4, Calcula);
   Soma := 0;
   for I := 0 to High(Quadrados) do
      Inc(Soma, Quadrados[I]);
   Confere(Soma = 332833500, 'soma');

   Capturou := False;
   try
      ExecutarEmParalelo(200, 4, FalhaNoMeio);
   except
      on E: ELote do
         Capturou := Pos('item 50: EConvertError', E.Message) = 1;
   end;
   Confere(Capturou, 'erro da thread chega ao chamador');
   Writeln('ok');
end.
```

## Fila limitada com consumidores

Quando a fila enche, `TentaEnfileirar` devolve `False`: o chamador decide (responder 429, esperar ou descartar com registro). Uma falha em um item não derruba o consumidor.

```pascal
program FilaDeTrabalho;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   {$IFDEF UNIX}cthreads,{$ENDIF}
   SysUtils, Classes, SyncObjs, Generics.Collections;

type
   TFila = class
   private
      FItens: TQueue<Integer>;
      FTrava: TCriticalSection;
      FSinal: TEvent;
      FCapacidade: Integer;
      FFechada: Boolean;
   public
      constructor Create(ACapacidade: Integer);
      destructor Destroy; override;
      function TentaEnfileirar(AItem: Integer): Boolean;
      function Retirar(out AItem: Integer): Boolean; // False: fechada e vazia
      procedure Fechar;
   end;

   TConsumidor = class(TThread)
   private
      FFila: TFila;
   protected
      procedure Execute; override;
   public
      Processados, Falhas: Integer; // ler só depois de WaitFor
      constructor Create(AFila: TFila);
   end;

constructor TFila.Create(ACapacidade: Integer);
begin
   inherited Create;
   FCapacidade := ACapacidade;
   FItens := TQueue<Integer>.Create;
   FTrava := TCriticalSection.Create;
   FSinal := TEvent.Create(nil, True, False, '');
end;

destructor TFila.Destroy;
begin
   FSinal.Free;
   FTrava.Free;
   FItens.Free;
   inherited;
end;

function TFila.TentaEnfileirar(AItem: Integer): Boolean;
begin
   FTrava.Enter;
   try
      Result := (not FFechada) and (FItens.Count < FCapacidade);
      if Result then
      begin
         FItens.Enqueue(AItem);
         FSinal.SetEvent;
      end;
   finally
      FTrava.Leave;
   end;
end;

function TFila.Retirar(out AItem: Integer): Boolean;
begin
   AItem := 0;
   repeat
      FTrava.Enter;
      try
         if FItens.Count > 0 then
         begin
            AItem := FItens.Dequeue;
            Exit(True);
         end;
         if FFechada then
            Exit(False);
         FSinal.ResetEvent; // dentro da trava: nenhum aviso se perde
      finally
         FTrava.Leave;
      end;
      FSinal.WaitFor(INFINITE);
   until False;
end;

procedure TFila.Fechar;
begin
   FTrava.Enter;
   try
      FFechada := True;
      FSinal.SetEvent;
   finally
      FTrava.Leave;
   end;
end;

constructor TConsumidor.Create(AFila: TFila);
begin
   FFila := AFila;
   inherited Create(False);
end;

procedure TConsumidor.Execute;
var
   Item: Integer;
begin
   while FFila.Retirar(Item) do
   try
      if Item mod 10 = 0 then
         raise Exception.Create('item rejeitado');
      Inc(Processados);
   except
      on E: Exception do
         Inc(Falhas); // em produção: registrar item, classe e mensagem
   end;
end;

procedure Confere(ACondicao: Boolean; const ACaso: string);
begin
   if not ACondicao then
   begin
      Writeln('falhou: ', ACaso);
      Halt(1);
   end;
end;

var
   Fila: TFila;
   Consumidores: array[0..2] of TConsumidor;
   I, Ok, Ruins: Integer;
begin
   Fila := TFila.Create(8);
   try
      for I := 0 to High(Consumidores) do
         Consumidores[I] := nil;
      try
         for I := 0 to High(Consumidores) do
            Consumidores[I] := TConsumidor.Create(Fila);
         for I := 1 to 100 do
            while not Fila.TentaEnfileirar(I) do
               Sleep(1);
      finally
         Fila.Fechar; // sempre, ou os consumidores esperam para sempre
         Ok := 0;
         Ruins := 0;
         for I := 0 to High(Consumidores) do
         begin
            if Consumidores[I] <> nil then
            begin
               Consumidores[I].WaitFor;
               Inc(Ok, Consumidores[I].Processados);
               Inc(Ruins, Consumidores[I].Falhas);
            end;
            Consumidores[I].Free;
         end;
      end;
      Confere((Ok = 90) and (Ruins = 10), 'totais');
      Writeln('ok');
   finally
      Fila.Free;
   end;
end.
```

## Multiprocessamento

Processos não compartilham memória: a falha de um não corrompe os outros. Passe trabalho por argumento, arquivo, fila, banco ou *pipe*; confira **sempre** o código de saída e dê tempo limite à espera em produção.

```pascal
program Processos;
{$MODE DELPHI}{$H+}
uses
   SysUtils, Classes, process;

// O mesmo binário é pai e filho. A parte 3 falha de propósito.
procedure ExecutarParte(AParte: Integer);
begin
   if AParte = 3 then
      ExitCode := 3; // não use Halt: ele pula finally e deixa temporários sem liberar
end;

procedure Coordenar;
var
   Filhos: array[1..4] of TProcess;
   I: Integer;
   Falhas: string;
begin
   for I := Low(Filhos) to High(Filhos) do
      Filhos[I] := nil;
   try
      for I := Low(Filhos) to High(Filhos) do
      begin
         Filhos[I] := TProcess.Create(nil);
         Filhos[I].Executable := ParamStr(0);
         Filhos[I].Parameters.Add('--parte');
         Filhos[I].Parameters.Add(IntToStr(I));
         Filhos[I].Execute;
      end;
      Falhas := '';
      for I := Low(Filhos) to High(Filhos) do
      begin
         Filhos[I].WaitOnExit;
         // no FPC 3.2.2 em Linux, ExitCode fica 0 aqui: confira ExitStatus também
         if (Filhos[I].ExitStatus <> 0) or (Filhos[I].ExitCode <> 0) then
            Falhas := Falhas + Format('%d:%d;', [I, Filhos[I].ExitStatus]);
      end;
      if Falhas <> '3:3;' then
      begin
         Writeln('falhou: ', Falhas);
         ExitCode := 1;
      end
      else
         Writeln('ok');
   finally
      for I := Low(Filhos) to High(Filhos) do
         Filhos[I].Free;
   end;
end;

begin
   if ParamStr(1) = '--parte' then
      ExecutarParte(StrToInt(ParamStr(2)))
   else
      Coordenar;
end.
```

Medido no FPC 3.2.2 em Linux, depois de `WaitOnExit`:

| Como o filho terminou | `ExitCode` | `ExitStatus` |
|-----------------------|-----------|--------------|
| `ExitCode := 3` | 0 | 3 |
| Exceção não tratada | 0 | 217 |
| Encerrado por `Terminate` | 0 | -15 |
| Falha de segmentação | 0 | -139 |

No Delphi, use `CreateProcess` com `WaitForSingleObject` e `GetExitCodeProcess` no Windows (ver `bmad-delphi`).

## Como procurar defeitos de concorrência

- Repita o teste centenas de vezes, variando o número de *threads* e de CPUs.
- Registre o identificador da *thread* no log (`TThread.CurrentThread.ThreadID`).
- Compile com verificação de vazamento e de faixa (`-gh -gl -Cr -Co` no FPC).
- Não conte com o Valgrind no FPC 3.2.2: no teste (Valgrind 3.26, `-gv`), o Helgrind abortou e não apontou a linha da corrida.
- A revisão do código é a defesa principal: liste cada variável usada por mais de uma *thread* e qual trava a protege.
