# Consumir APIs REST

## Toda chamada de saída

Tempo limite de conexão e de resposta; status conferido antes de ler o corpo; JSON validado como entrada hostil; repetição só quando for seguro (`resiliencia-observabilidade.md`); cliente isolado atrás de uma interface, para testar com um falso.

## Certificado: teste, não presuma

Antes de publicar, confirme os três casos: certificado legítimo **aceito**; autoassinado **recusado**; certificado válido de **outro nome** recusado.

| Cliente | Comportamento |
|---------|---------------|
| `THTTPClient` (Delphi) | Valida pelo sistema. Não instale `OnValidateServerCertificate` que aceite tudo |
| `TFPHTTPClient` (FPC 3.2.2) | **Não valida por padrão**: aceitou autoassinado de outro nome. Com `VerifyPeerCert`, recusou também o legítimo no teste (Linux, OpenSSL 3) |
| `libcurl` | Valida cadeia e nome por padrão; passou nos três casos |
| `RESTRequest4Delphi` | O motor NetHTTP (`RR4D_NETHTTP`) aceita qualquer certificado ([issue #214](https://github.com/viniciussanchez/RESTRequest4Delphi/issues/214)) e usa tempo limite de 900 s: não use assim em produção |

No mesmo teste, o FPC 3.2.2 não carregou o OpenSSL 3 sem `openssl.DLLVersions[1] := '.3'`.

## HTTPS verificado no FPC com libcurl

Compilado no FPC 3.2.2 e testado em Linux: aceitou o certificado legítimo com a CA informada em `CA_INTERNA`; recusou nome diferente e CA desconhecida (código 60). O ramo Windows não foi testado. Em servidor, chame `curl_global_init` uma vez na subida, antes de criar *threads*.

```pascal
program ClienteHttps;
{$MODE DELPHI}{$H+}
uses
   SysUtils, dynlibs;

const
   CURLOPT_URL = 10002;
   CURLOPT_CAINFO = 10065;
   CURLOPT_TIMEOUT = 13;
   CURLOPT_CONNECTTIMEOUT = 78;
   CURLOPT_NOSIGNAL = 99;

type
   TInit = function: Pointer; cdecl;
   TSetOpt = function(AHandle: Pointer; AOpcao: Integer): Integer; cdecl; varargs;
   TPerform = function(AHandle: Pointer): Integer; cdecl;
   TCleanup = procedure(AHandle: Pointer); cdecl;

function Buscar(const AUrl, ACaInterna: AnsiString): Integer;
var
   Biblioteca: TLibHandle;
   Init: TInit;
   SetOpt: TSetOpt;
   Perform: TPerform;
   Cleanup: TCleanup;
   Handle: Pointer;
begin
   Biblioteca := LoadLibrary({$IFDEF MSWINDOWS}'libcurl.dll'{$ELSE}'libcurl.so.4'{$ENDIF});
   if Biblioteca = NilHandle then
      raise Exception.Create('libcurl não encontrada');
   try
      Pointer(@Init) := GetProcedureAddress(Biblioteca, 'curl_easy_init');
      Pointer(@SetOpt) := GetProcedureAddress(Biblioteca, 'curl_easy_setopt');
      Pointer(@Perform) := GetProcedureAddress(Biblioteca, 'curl_easy_perform');
      Pointer(@Cleanup) := GetProcedureAddress(Biblioteca, 'curl_easy_cleanup');
      Handle := Init();
      if Handle = nil then
         raise Exception.Create('curl_easy_init falhou');
      try
         SetOpt(Handle, CURLOPT_URL, PAnsiChar(AUrl));
         if ACaInterna <> '' then // CA própria, sem desligar a validação
            SetOpt(Handle, CURLOPT_CAINFO, PAnsiChar(ACaInterna));
         SetOpt(Handle, CURLOPT_CONNECTTIMEOUT, Int64(5));
         SetOpt(Handle, CURLOPT_TIMEOUT, Int64(15));
         SetOpt(Handle, CURLOPT_NOSIGNAL, Int64(1));
         Result := Perform(Handle); // a validação do certificado fica no padrão: ligada
      finally
         Cleanup(Handle);
      end;
   finally
      UnloadLibrary(Biblioteca);
   end;
end;

var
   Codigo: Integer;
begin
   if ParamCount = 0 then
   begin
      Writeln('uso: ', ExtractFileName(ParamStr(0)), ' <url>');
      Exit;
   end;
   Codigo := Buscar(AnsiString(ParamStr(1)),
      AnsiString(GetEnvironmentVariable('CA_INTERNA')));
   Writeln;
   Writeln('código curl: ', Codigo);
   if Codigo <> 0 then
      ExitCode := 1;
end.
```

Esse exemplo escreve o corpo na saída padrão; em serviço, defina `CURLOPT_WRITEFUNCTION` e limite o tamanho recebido.
