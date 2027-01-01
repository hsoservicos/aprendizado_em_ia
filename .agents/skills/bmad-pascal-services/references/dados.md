# Dados

Os trechos Delphi desta referência não foram compilados aqui.

## Conexões

- **Uma conexão por requisição** (ou por *thread*), nunca um `TFDConnection` global.
- Dimensione o *pool* pelo que o banco aguenta: instâncias × máximo do *pool* precisa caber no limite do servidor.
- Tempo limite para obter conexão e para executar comando.

Delphi, FireDAC com *pool*:

```pascal
// uma vez, na subida
Parametros := TStringList.Create;
try
   Parametros.Add('DriverID=PG');
   Parametros.Add('Server=' + Config.Servidor);
   Parametros.Add('Database=' + Config.Banco);
   Parametros.Add('User_Name=' + Config.Usuario);
   Parametros.Add('Password=' + Config.Senha);
   Parametros.Add('Pooled=True');
   Parametros.Add('POOL_MaximumItems=20');
   FDManager.AddConnectionDef('Api', 'PG', Parametros);
finally
   Parametros.Free;
end;

// a cada requisição
Conexao := TFDConnection.Create(nil);
try
   Conexao.ConnectionDefName := 'Api';
   // consultas
finally
   Conexao.Free; // devolve ao pool
end;
```

No FPC, o SQLdb não traz *pool*: use o do componente escolhido (por exemplo, ZeosLib) ou um externo, como o PgBouncer.

## Transações

- Curtas, explícitas, no caso de uso; `Commit` no sucesso, `Rollback` e `raise` na falha.
- Nenhuma chamada HTTP ou espera por usuário dentro da transação.
- Concorrência: coluna de versão (`update ... where id = :id and versao = :versao`) e 412/409 quando nada for alterado.

## Outbox

Gravar no banco e publicar na fila são duas operações; uma pode falhar. Grave o evento na **mesma transação**:

```sql
begin;
insert into pedido (id, cliente_id, total_centavos) values (:id, :cliente, :total);
insert into outbox (id, tipo, corpo, criado_em) values (:evento, 'pedido.criado', :corpo, current_timestamp);
commit;
```

Um processo separado lê a `outbox`, publica e marca como enviado. A publicação pode repetir: o consumidor precisa ser idempotente.

## Esquema

- Migrações versionadas e aplicadas por ferramenta, fora da subida do serviço quando houver várias instâncias.
- Mudança compatível em duas etapas (acrescentar → migrar → remover), para a versão anterior continuar funcionando.
- Usuário do serviço sem permissão de alterar esquema.
