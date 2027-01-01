# Integração

Os trechos marcados como Delphi não foram compilados aqui; o programa de fronteira de DLL compila no Free Pascal.

## Banco de dados

| Tecnologia | Situação |
|------------|----------|
| BDE (`TTable`, `TQuery`) | Descontinuada, sem Win64. Não use em código novo |
| dbExpress (`TSQL*`) | Delphi 6+ |
| ADO / dbGo (`TADO*`) | Windows; depende de provedor OLE DB instalado |
| FireDAC (`TFD*`) | Incluído a partir do XE5; conexão remota depende da edição |

Delphi, com FireDAC:

```pascal
Query.SQL.Text := 'select id, nome from cliente where cidade = :cidade';
Query.ParamByName('cidade').AsString := Cidade;
Query.Open;
```

- Nunca concatene entrada do usuário no SQL.
- Transação explícita com `Commit` e `Rollback` em `try ... except ... raise`.
- Uma conexão por thread.

## HTTP, REST e JSON

Para **criar** APIs REST e serviços (Horse, Windows e Linux), use a skill `bmad-pascal-services`.

| Versão | HTTP | JSON |
|--------|------|------|
| Delphi 7 | Indy 9, ou `WinHttp.WinHttpRequest.5.1` via COM para usar o TLS do Windows | Biblioteca de terceiros |
| 2009/2010 a XE5 | Indy; componentes REST no XE5 | `DBXJSON` |
| XE6 a XE7 | Indy e REST | `System.JSON` |
| XE8+ | `System.Net.HttpClient` (`THTTPClient`) | `System.JSON` |

Indy exige bibliotecas OpenSSL compatíveis; Indy antigo não negocia TLS atual. Não desative a validação de certificado.

- Trate status HTTP, tempo limite e corpo inválido.
- `ParseJSONValue` retorna `nil` em JSON inválido e o resultado é seu: libere.
- Token é texto **opaco**: não presuma tamanho nem formato, e dimensione colunas com folga (há emissores com mais de 500 caracteres).
- Segredo vem de configuração protegida, nunca do fonte, do `.dfm` ou do log.

## DLL

Não passe `string`, array dinâmico ou objeto na fronteira, salvo entre módulos do mesmo compilador com pacotes ou `ShareMem`. O chamador aloca, a DLL preenche e retorna o tamanho necessário. Exceção não atravessa a fronteira.

```pascal
program Fronteira;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}
uses
   SysUtils;

// Retorna o número de caracteres necessários, sem o terminador; -1 em erro.
function ObterNome(ABuffer: PWideChar; ACapacidade: Integer): Integer; stdcall;
const
   Nome: UnicodeString = 'Integrador';
begin
   try
      Result := Length(Nome);
      if (ABuffer <> nil) and (ACapacidade > Result) then
         Move(PWideChar(Nome)^, ABuffer^, (Result + 1) * SizeOf(WideChar));
   except
      Result := -1;
   end;
end;

var
   Tamanho: Integer;
   Texto: UnicodeString;
begin
   Tamanho := ObterNome(nil, 0);
   SetLength(Texto, Tamanho);
   ObterNome(PWideChar(Texto), Tamanho + 1);
   Writeln(AnsiString(Texto));
end.
```

- Use `stdcall` dos dois lados para chamadores de outras linguagens em Win32.
- Processo 64 bits não carrega DLL 32 bits. Migre os dois ou isole em outro processo.

## COM

- Exponha contratos como interfaces com GUID; em automação use `safecall`.
- Cada thread que usa COM chama `CoInitialize` e `CoUninitialize`.

## Win64

- Ponteiro e handle cabem em `NativeInt`, `NativeUInt`, `WPARAM` ou `LPARAM`, nunca em `Integer`.
- `Extended` tem 8 bytes no Win64 e 10 no Win32: confira arquivos binários, cálculos financeiros e interoperação.
- Assembly inline precisa ser revisto.

Fonte: [conversão para 64 bits](https://docwiki.embarcadero.com/RADStudio/Sydney/en/Converting_32-bit_Delphi_Applications_to_64-bit_Windows).
