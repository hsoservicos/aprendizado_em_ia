# Segurança

## OWASP API Security Top 10 (2023) no código

| Risco | Controle |
|-------|----------|
| API1 Autorização por objeto (BOLA) | Toda consulta por id filtra também pelo dono/empresa do chamador |
| API2 Autenticação quebrada | Padrões de mercado; limite de tentativas; sem senha na URL |
| API3 Autorização por propriedade | DTOs de entrada e saída explícitos; nunca a linha inteira |
| API4 Consumo sem limite | Tamanho, paginação, tempo limite, taxa por cliente |
| API5 Autorização por função | Rotas administrativas com verificação própria, negando por padrão |
| API6 Abuso de fluxo de negócio | Limite por operação sensível; idempotência |
| API7 SSRF | URL fornecida pelo cliente só de lista permitida; bloqueie rede interna e redirecionamento |
| API8 Configuração insegura | CORS restrito, TLS, erros genéricos, sem rota de depuração |
| API9 Inventário | OpenAPI de tudo o que está publicado; versões antigas desligadas |
| API10 Consumo inseguro de APIs | Valide a resposta de terceiros como entrada hostil |

## Autenticação

- Prefira um provedor de identidade com OAuth 2.0 / OpenID Connect a senhas próprias. Siga a [RFC 9700](https://datatracker.ietf.org/doc/rfc9700/): *authorization code* com PKCE; sem os fluxos implícito e de senha.
- Máquina a máquina: *client credentials* ou mTLS.
- Senha armazenada: Argon2id, scrypt, bcrypt ou PBKDF2 com muitas iterações, com biblioteca mantida. Nunca MD5/SHA simples.

## JWT (RFC 8725)

1. Algoritmo fixado pelo servidor; recuse `none` e qualquer outro.
2. Exija `exp`; valide `nbf`, `iss` e `aud`.
3. **Compare tempo em UTC** (`exp` é UTC). Não confie que a biblioteca faz isso na sua plataforma: teste.
4. Assinatura comparada em tempo constante.
5. Chave longa e aleatória, fora do fonte; com mais de um emissor, RS256/ES256 com rotação por `kid`.
6. Token só no cabeçalho `Authorization`.

## Testes negativos obrigatórios

Rode contra o serviço em execução, em cada plataforma alvo e com o fuso do servidor de produção:

| Envie | Esperado |
|-------|----------|
| Sem credencial; credencial malformada; cabeçalho vazio | 401, nunca 500 |
| Token expirado há 1 minuto (além da tolerância) | 401 |
| Token sem `exp`; `alg: none`; assinatura alterada | 401 |
| Token de outra área, outro emissor ou outra `aud` | 401/403 |
| Credencial na *query string* | 401 |
| Senha contendo `:` (Basic) | Aceita se correta |
| Id de objeto de outro usuário | 403/404 |
| Rota protegida com credencial ruim | *Handler* não executa (confira no log) |
| Origem CORS não listada | Sem `Access-Control-Allow-Origin` |
| Erro interno provocado | Corpo genérico |

## Verificação de tempo e comparação constante

O trecho assume claims de um token **cuja assinatura já foi conferida** por biblioteca de JWT. Não implemente a criptografia do token.

```pascal
program ValidacaoDeToken;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils, DateUtils;

// O tempo não depende do conteúdo; apenas o tamanho pode vazar.
function IguaisTempoConstante(const A, B: TBytes): Boolean;
var
   I, Diferenca: Integer;
begin
   if Length(A) <> Length(B) then
      Exit(False);
   Diferenca := 0;
   for I := 0 to High(A) do
      Diferenca := Diferenca or (A[I] xor B[I]);
   Result := Diferenca = 0;
end;

function AgoraUtcUnix: Int64;
begin
   {$IFDEF FPC}
   Result := DateTimeToUnix(LocalTimeToUniversal(Now));
   {$ELSE}
   Result := DateTimeToUnix(Now, False); // False: a entrada está em hora local
   {$ENDIF}
end;

function ClaimsDeTempoValidos(AExp, ANbf, AAgora, ATolerancia: Int64): Boolean;
begin
   if AExp <= 0 then
      Exit(False); // sem exp: recusa
   if AAgora >= AExp + ATolerancia then
      Exit(False);
   Result := (ANbf <= 0) or (AAgora + ATolerancia >= ANbf);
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
   Agora: Int64;
begin
   Agora := AgoraUtcUnix;
   Confere(ClaimsDeTempoValidos(Agora + 300, 0, Agora, 30), 'válido');
   Confere(not ClaimsDeTempoValidos(Agora - 60, 0, Agora, 30), 'expirado');
   Confere(not ClaimsDeTempoValidos(0, 0, Agora, 30), 'sem exp');
   Confere(not ClaimsDeTempoValidos(Agora + 600, Agora + 300, Agora, 30), 'ainda não vale');
   Confere(IguaisTempoConstante(TBytes.Create(1, 2), TBytes.Create(1, 2)), 'iguais');
   Confere(not IguaisTempoConstante(TBytes.Create(1, 2), TBytes.Create(1, 3)), 'diferentes');
   Writeln('ok');
end.
```

## Segredos e LGPD

- Ambiente, cofre (Credential Manager/DPAPI no Windows; `systemd` `LoadCredential` no Linux) ou gerenciador de segredos. Nunca no fonte, `.dfm`, `.ini` versionado, imagem ou log.
- Token é texto opaco: não presuma tamanho nem formato; dimensione colunas com folga.
- Dado pessoal: colete o mínimo, não registre em log, defina retenção.
