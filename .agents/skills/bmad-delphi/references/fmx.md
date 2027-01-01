# FMX (FireMonkey)

Disponível a partir do XE2. Os trechos desta página são **só Delphi** e não foram compilados aqui.

| Plataforma | Desde | Observação |
|------------|-------|-----------|
| Windows 32 e 64, macOS | XE2 | — |
| iOS | XE4 | Compilar e assinar exige macOS com PAServer |
| Android | XE5 | SDK e nível de API variam por versão |
| macOS ARM 64 | 11 | — |

## Regras de desenho

- Monte o layout com `Align`, `Anchors`, `TLayout`, `TGridPanelLayout` e margens, não com posições fixas.
- Use `TMultiView` para navegação adaptável e vistas por plataforma no designer quando o layout divergir.
- Lista longa: `TListView` ou grade virtualizada; um `TVertScrollBox` com centenas de controles fica lento.
- Estilo em `TStyleBook`; não repita cor e fonte controle a controle.

## Threads e diálogos

```pascal
TTask.Run(
   procedure
   var
      Dados: string;
   begin
      Dados := BuscarDados;          // fora da thread principal
      TThread.Queue(nil,
         procedure
         begin
            MemoSaida.Text := Dados;   // interface só aqui
         end);
   end);
```

Garanta que o formulário ainda existe quando a tarefa terminar. No mobile, diálogos modais não bloqueiam: use `FMX.DialogService` com callback.

## Serviços de plataforma

```pascal
var Clip: IFMXClipboardService;
if TPlatformServices.Current.SupportsPlatformService(IFMXClipboardService, Clip) then
   Clip.SetClipboard(Texto);
```

## Permissões no Android

A API `System.Permissions` existe a partir do 10.3, e os tipos do callback mudaram no Delphi 11. Confirme a assinatura no `System.Permissions.pas` da versão instalada.

```pascal
uses System.Permissions, System.Types, Androidapi.JNI.Os, Androidapi.Helpers;

PermissionsService.RequestPermissions(
   [JStringToString(TJManifest_permission.JavaClass.CAMERA)],
   procedure(const APermissions: {$IF CompilerVersion >= 35.0}TClassicStringDynArray{$ELSE}TArray<string>{$ENDIF};
      const AGrantResults: {$IF CompilerVersion >= 35.0}TClassicPermissionStatusDynArray{$ELSE}TArray<TPermissionStatus>{$ENDIF})
   begin
      if (Length(AGrantResults) = 1) and (AGrantResults[0] = TPermissionStatus.Granted) then
         AbrirCamera
      else
         AvisarPermissaoNegada;
   end);
```

Além do pedido em execução, marque a permissão em *Project Options > Uses Permissions*. No iOS, preencha as descrições de uso (`NS...UsageDescription`) em *Version Info*.

## Memória e arquivos

- A partir do 10.4 o mobile usa o mesmo modelo do Windows: libere o que criar. Código mobile anterior pode depender de ARC e vazar após a migração.
- Use `System.IOUtils.TPath` para pastas; não monte caminhos com `\`.

Fontes: [mudança de permissões no Delphi 11](https://delphiworlds.com/2021/09/taking-it-to-11/), [memória unificada no 10.4](https://dalijap.blogspot.com/2020/03/unified-memory-management-coming-with.html).
