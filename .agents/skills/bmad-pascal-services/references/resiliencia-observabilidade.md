# Resiliência e observabilidade

## Falhas

| Mecanismo | Regra |
|-----------|-------|
| Tempo limite | Em toda chamada de saída, menor que o do seu chamador |
| Repetição | Só operação idempotente; poucas tentativas; espera exponencial com teto e variação aleatória; em **uma** camada só |
| *Circuit breaker* | Após falhas seguidas, falhe rápido por um período |
| Contrapressão | Fila e *pool* limitados; responda 429/503 em vez de acumular |
| Degradação | Decida o que responder sem a dependência (cache, parcial, 503) |

Repita em 429, 502, 503, 504 e falha de conexão; respeite `Retry-After`. Não repita 400, 401, 403, 404 ou 422.

```pascal
program Resiliencia;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   {$IFDEF UNIX}cthreads,{$ENDIF}
   SysUtils, SyncObjs;

// espera sorteada entre zero e o teto exponencial ("full jitter")
function EsperaMs(ATentativa, ABaseMs, ATetoMs: Integer): Integer;
var
   Limite: Int64;
   I: Integer;
begin
   Limite := ABaseMs;
   for I := 2 to ATentativa do
      if Limite < ATetoMs then
         Limite := Limite * 2;
   if Limite > ATetoMs then
      Limite := ATetoMs;
   Result := Random(Integer(Limite) + 1);
end;

type
   TDisjuntor = class
   private
      FTrava: TCriticalSection;
      FFalhas, FLimite: Integer;
      FPausaMs, FAbertoAte: Int64;
   public
      constructor Create(ALimite: Integer; APausaMs: Int64);
      destructor Destroy; override;
      // o relógio (em ms, monotônico) vem de fora para permitir teste
      function Permite(AAgoraMs: Int64): Boolean;
      procedure Sucesso;
      procedure Falha(AAgoraMs: Int64);
   end;

constructor TDisjuntor.Create(ALimite: Integer; APausaMs: Int64);
begin
   inherited Create;
   FTrava := TCriticalSection.Create;
   FLimite := ALimite;
   FPausaMs := APausaMs;
end;

destructor TDisjuntor.Destroy;
begin
   FTrava.Free;
   inherited;
end;

function TDisjuntor.Permite(AAgoraMs: Int64): Boolean;
begin
   FTrava.Enter;
   try
      Result := AAgoraMs >= FAbertoAte;
      // meio aberto: só uma sondagem por período
      if Result and (FFalhas >= FLimite) then
         FAbertoAte := AAgoraMs + FPausaMs;
   finally
      FTrava.Leave;
   end;
end;

procedure TDisjuntor.Sucesso;
begin
   FTrava.Enter;
   try
      FFalhas := 0;
      FAbertoAte := 0;
   finally
      FTrava.Leave;
   end;
end;

procedure TDisjuntor.Falha(AAgoraMs: Int64);
begin
   FTrava.Enter;
   try
      Inc(FFalhas);
      if FFalhas >= FLimite then
         FAbertoAte := AAgoraMs + FPausaMs;
   finally
      FTrava.Leave;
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
   Disjuntor: TDisjuntor;
   I: Integer;
begin
   Randomize;
   for I := 1 to 20 do
      Confere(EsperaMs(I, 100, 2000) <= 2000, 'teto');
   Disjuntor := TDisjuntor.Create(2, 1000);
   try
      Disjuntor.Falha(0);
      Confere(Disjuntor.Permite(1), 'uma falha não abre');
      Disjuntor.Falha(10);
      Confere(not Disjuntor.Permite(500), 'aberto');
      Confere(Disjuntor.Permite(1010), 'sondagem');
      Confere(not Disjuntor.Permite(1011), 'só uma sondagem');
      Disjuntor.Sucesso;
      Confere(Disjuntor.Permite(1012), 'fechado');
      Writeln('ok');
   finally
      Disjuntor.Free;
   end;
end.
```

## Saúde

| Sonda | Responde | Não faça |
|-------|----------|----------|
| `/health/live` | O processo está vivo | Consultar banco: a queda dele reiniciaria tudo |
| `/health/ready` | Pode receber tráfego; 503 ao encerrar | Falhar por dependência compartilhada sem pensar: todas as instâncias saem juntas |
| Partida | Terminou de subir | Usar o tempo limite da sonda de vida |

## Log

- Uma linha JSON por evento, na saída padrão: hora UTC, nível, serviço, `traceId`, rota (o modelo, não a URL), status, duração.
- Propague [`traceparent`](https://www.w3.org/TR/trace-context/) ou gere um identificador por requisição e devolva-o na resposta.
- Nunca registre `Authorization`, *cookie*, senha, corpo com dado pessoal ou segredo.
- Em serviço, `Writeln` concorrente precisa de trava, e serviço Windows não tem console: use arquivo com rotação ou o Event Log.

## Métricas

Taxa, erros e duração por rota; uso do *pool*; tamanho de filas; requisições ativas (`THorse.ActiveRequests`). Alerte por sintoma percebido pelo usuário. Não há SDK oficial de OpenTelemetry para Object Pascal: exporte por coletor (log estruturado, Prometheus em texto) ou avalie bibliotecas de terceiros.
