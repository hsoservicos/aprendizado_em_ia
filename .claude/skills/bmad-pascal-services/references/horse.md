# Horse

[Horse](https://github.com/HashLoad/horse) é um framework web no estilo Express para Delphi (XE7+) e Free Pascal (recomendado 3.2.2), licença MIT. Conferido na versão **3.3.18** (2026-12-30).

## Versão mínima: 3.3.18

| Aviso | Afeta | Efeito |
|-------|-------|--------|
| [GHSA-8x4m-mr77-28vw](https://github.com/HashLoad/horse/security/advisories/GHSA-8x4m-mr77-28vw) | 2.0.0 a 3.3.17, roteador padrão | *Middleware* de rota que não chama `Next` não impede o *handler* de executar: a autorização é contornada |
| [GHSA-q998-mg6f-xv5w](https://github.com/HashLoad/horse/security/advisories/GHSA-q998-mg6f-xv5w) | 3.3.0 a 3.3.17, epoll | *Request smuggling* |

Em projeto existente, confira a versão em `boss.json`/`boss-lock.json` ou na cópia do fonte. Antes de atualizar, revise os *middlewares*: a partir da correção, esquecer `Next` interrompe a cadeia. Consulte os [avisos](https://github.com/HashLoad/horse/security/advisories) a cada projeto.

## Três escolhas independentes

| Eixo | *Define* | Opções |
|------|----------|--------|
| *Provider* (transporte) | `HORSE_PROVIDER_*` | Indy (padrão no Delphi), fphttpserver (padrão no FPC), `EPOLL` (Linux), `IOCP` e `HTTPSYS` (Windows), `CROSSSOCKET`, `MORMOT`, `ICS`, `NGHTTP2` (pacotes externos) |
| Tipo de aplicação | `HORSE_APPTYPE_*` | Console (padrão), `VCL`, `DAEMON`, `LCL` |
| Hospedado | `HORSE_HOST_*` | `APACHE`, `ISAPI`, `CGI`, `FCGI` |

Comece pelo *provider* padrão e troque apenas com medição. Provedores externos têm licença e manutenção próprias: confira antes de adotar.

## Concorrência: meça

- Indy e fphttpserver atendem requisições em *threads*: todo estado compartilhado precisa de proteção (`bmad-objectpascal`, `references/concorrencia.md`).
- **epoll em FPC executa os *handlers* na *thread* de I/O** (a unit define `HORSE_EPOLL_SYNCHRONOUS`), e `PipelineWorkerThreads` só vale no Delphi. Medido em máquina de 2 CPUs: N requisições de 1 s levaram N segundos no epoll e 1 s no *provider* padrão. Não faça I/O bloqueante em epoll no FPC.
- IOCP, HTTP.sys e provedores externos não foram medidos aqui.

## Limites

| Propriedade | Onde vale |
|-------------|-----------|
| `THorse.MaxBodySize` | Só epoll e IOCP. No *provider* padrão do FPC, um corpo de 4 MB passou com limite de 1 MB |
| `THorse.MaxConnections` | Indy |

Imponha o limite de corpo também no proxy reverso (`client_max_body_size` no nginx).

## Escuta e TLS

- `THorse.Listen(porta)` escuta em `0.0.0.0`. Atrás de proxy, informe `'127.0.0.1'`.
- Prefira terminar TLS no proxy reverso. Nos provedores internos, opções avançadas de TLS 1.3 não são aceitas, e o Indy distribuído com o Delphi vai até TLS 1.2.

## Ciclo de vida e desligamento

- `StopListenGraceful(ms)` para de aceitar e espera as requisições em andamento; `THorse.IsShuttingDown` e `THorse.ActiveRequests` servem à prontidão e às métricas.
- O epoll não implementa a drenagem com tempo limite (herda a parada simples).
- `AddOnBeforeListen`, `AddOnAfterListen`, `AddOnBeforeStop`, `AddOnAfterStop` para abrir e fechar recursos.

## Serviço base

Compila no FPC 3.2.2 contra o Horse 3.3.18. Uma variante com rotas de teste (uma lenta e uma com falha provocada) foi executada em Linux com o *provider* padrão e com epoll: saúde, erro no formato RFC 9457, escuta só no *loopback* e término de requisição em andamento após `SIGTERM`. O ramo Delphi não foi compilado.

```pascal
program ServicoBase;
{$IFDEF FPC}{$MODE DELPHI}{$H+}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   {$IFDEF UNIX}cthreads, BaseUnix,{$ENDIF}
   SysUtils, Horse;

const
   LimiteCorpo = 1024 * 1024;

// RFC 9457: corpo de erro sem detalhe interno. Os textos são constantes do
// próprio serviço; texto vindo de fora exige a biblioteca JSON, não Format.
procedure Problema(Res: THorseResponse; AStatus: Integer; const ATitulo: string);
begin
   Res.Status(AStatus)
      .Send(Format('{"type":"about:blank","title":"%s","status":%d}', [ATitulo, AStatus]))
      .ContentType('application/problem+json');
end;

procedure Vivo(Req: THorseRequest; Res: THorseResponse);
begin
   Res.Send('ok');
end;

procedure Pronto(Req: THorseRequest; Res: THorseResponse);
begin
   // acrescente aqui as dependências sem as quais o serviço não atende
   if THorse.IsShuttingDown then
      Problema(Res, 503, 'Encerrando')
   else
      Res.Send('ok');
end;

{$IFDEF UNIX}
procedure AoEncerrar(Sinal: LongInt); cdecl;
begin
   THorse.StopListenGraceful(10000);
end;
{$ENDIF}

var
   Porta: Integer;
begin
   Porta := StrToIntDef(GetEnvironmentVariable('PORT'), 9000);
   {$IFDEF UNIX}
   FpSignal(SIGTERM, @AoEncerrar);
   FpSignal(SIGINT, @AoEncerrar);
   {$ENDIF}

   THorse.MaxBodySize := LimiteCorpo; // só epoll e IOCP; ver "Limites"
   THorse.Get('/health/live', Vivo);
   THorse.Get('/health/ready', Pronto);

   // atrás de proxy reverso: escute só no loopback
   THorse.Listen(Porta, '127.0.0.1');
end.
```

No Delphi, o desligamento usa `SetConsoleCtrlHandler` no console Windows, o tratamento de sinal POSIX no Linux (o tipo `DAEMON` já trata `SIGTERM`) ou o evento de parada do `TService` (ver `implantacao.md`).

## Documentação do próprio projeto

O repositório traz guias em `doc/` (pt-BR) e *skills* para agentes em `doc/skills/`. Servem de consulta, mas revise os exemplos antes de copiar: há segredo escrito no fonte e devolução da mensagem de exceção ao cliente.
