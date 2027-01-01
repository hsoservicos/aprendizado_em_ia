# Desenho da API REST

## Recursos e métodos

- Substantivos no plural: `/pedidos`, `/pedidos/{id}/itens`.
- `GET` não altera estado. `PUT` substitui e é idempotente. `PATCH` altera parte. `DELETE` é idempotente.
- `POST` cria ou executa ação; para repetir com segurança, use chave de idempotência.

| Status | Quando |
|--------|--------|
| 200 / 201 (com `Location`) / 204 | Sucesso |
| 202 | Aceito para processar depois, com URL de acompanhamento |
| 400 / 422 | Requisição malformada / bem formada mas inválida |
| 401 / 403 / 404 | Não autenticado / sem permissão / inexistente (use 404 para não revelar objeto alheio) |
| 409 / 412 | Conflito de estado / pré-condição (`If-Match`) falhou |
| 413 / 415 / 429 | Corpo grande / tipo não aceito / excesso de requisições (`Retry-After`) |
| 500 / 502 / 503 / 504 | Falha interna / do serviço chamado / indisponível / tempo esgotado no chamado |

## Erros: RFC 9457

`Content-Type: application/problem+json` com `type`, `title`, `status`, `detail`, `instance`. Acrescente um `traceId` para achar o log. Nunca inclua pilha, SQL, caminho ou mensagem de exceção.

## Contrato

- OpenAPI é a fonte do contrato (versão mais recente: 3.2.x; confira o que suas ferramentas leem). Versione o arquivo junto do código.
- Datas em RFC 3339 **em UTC**; dinheiro como texto decimal ou inteiro em centavos, nunca `Double`; identificadores como texto.
- Campos desconhecidos na entrada: recuse ou ignore de forma declarada; nunca copie o JSON direto para o registro do banco.
- Versão no caminho (`/v1`). Acrescentar campo é compatível; remover, renomear ou mudar significado exige versão nova e prazo de convivência.

## Listas

Sempre paginadas, com limite máximo no servidor. Prefira cursor (`?depois=<id>&limite=50`) a deslocamento em tabelas grandes. Ordenação e filtro só por lista de colunas permitidas — nunca concatene o nome recebido no SQL.

## Idempotência

Para `POST` que cobra, grava ou envia algo, aceite o cabeçalho `Idempotency-Key` (ainda *draft* no IETF, não RFC):

| Situação | Resposta |
|----------|----------|
| Chave ausente onde é obrigatória | 400 |
| Chave nova | Processa e guarda a resposta |
| Mesma chave, mesmo corpo, já concluída | Devolve a resposta guardada |
| Mesma chave, em andamento | 409 |
| Mesma chave, corpo diferente | 422 |

O exemplo vale para **uma instância**. Com várias, use uma tabela com restrição única na chave (por cliente) e expiração.

```pascal
program Idempotencia;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   {$IFDEF UNIX}cthreads,{$ENDIF}
   SysUtils, SyncObjs, Generics.Collections;

type
   TSituacao = (siNova, siRepetida, siEmAndamento, siConflito);

   TRegistro = record
      Resumo: string;     // hash do corpo
      Resposta: string;
      Concluida: Boolean;
   end;

   TIdempotencia = class
   private
      FTrava: TCriticalSection;
      FItens: TDictionary<string, TRegistro>;
   public
      constructor Create;
      destructor Destroy; override;
      function Iniciar(const AChave, AResumo: string; out AResposta: string): TSituacao;
      procedure Concluir(const AChave, AResposta: string);
   end;

constructor TIdempotencia.Create;
begin
   inherited Create;
   FTrava := TCriticalSection.Create;
   FItens := TDictionary<string, TRegistro>.Create;
end;

destructor TIdempotencia.Destroy;
begin
   FItens.Free;
   FTrava.Free;
   inherited;
end;

function TIdempotencia.Iniciar(const AChave, AResumo: string; out AResposta: string): TSituacao;
var
   Registro: TRegistro;
begin
   AResposta := '';
   FTrava.Enter;
   try
      if not FItens.TryGetValue(AChave, Registro) then
      begin
         Registro.Resumo := AResumo;
         Registro.Resposta := '';
         Registro.Concluida := False;
         FItens.Add(AChave, Registro);
         Result := siNova;
      end
      else if Registro.Resumo <> AResumo then
         Result := siConflito
      else if not Registro.Concluida then
         Result := siEmAndamento
      else
      begin
         AResposta := Registro.Resposta;
         Result := siRepetida;
      end;
   finally
      FTrava.Leave;
   end;
end;

procedure TIdempotencia.Concluir(const AChave, AResposta: string);
var
   Registro: TRegistro;
begin
   FTrava.Enter;
   try
      if FItens.TryGetValue(AChave, Registro) then
      begin
         Registro.Resposta := AResposta;
         Registro.Concluida := True;
         FItens.AddOrSetValue(AChave, Registro);
      end;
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
   Chaves: TIdempotencia;
   Resposta: string;
begin
   Chaves := TIdempotencia.Create;
   try
      Confere(Chaves.Iniciar('k1', 'a', Resposta) = siNova, 'primeira vez');
      Confere(Chaves.Iniciar('k1', 'a', Resposta) = siEmAndamento, 'concorrente');
      Chaves.Concluir('k1', '201');
      Confere((Chaves.Iniciar('k1', 'a', Resposta) = siRepetida) and (Resposta = '201'), 'repetição');
      Confere(Chaves.Iniciar('k1', 'b', Resposta) = siConflito, 'outro corpo');
      Writeln('ok');
   finally
      Chaves.Free;
   end;
end.
```
