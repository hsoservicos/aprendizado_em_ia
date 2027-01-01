# VCL (Windows)

Os trechos desta página são **só Delphi** e não foram compilados aqui.

## Propriedade: `Owner` não é `Parent`

- `Owner` libera o componente. `Parent` define onde ele aparece.
- Controle criado em tempo de execução precisa dos dois.

```pascal
Botao := TButton.Create(Self);   // Self libera
Botao.Parent := PainelAcoes;     // sem Parent, não aparece
```

## Formulários

```pascal
Form := TFormCliente.Create(nil);
try
   if Form.ShowModal = mrOk then
      Gravar(Form.Cliente);
finally
   Form.Free;
end;
```

- Dentro de um evento do próprio formulário, use `Release`, ou `Action := caFree` no `OnClose`; nunca `Free`.
- Variável global de formulário criada pela IDE é acoplamento: evite em código novo.

## Threads

| Versão | Como atualizar a tela a partir de outra thread |
|--------|-----------------------------------------------|
| Delphi 7 | `Synchronize` com método sem parâmetros; passe dados por campos da thread |
| 2009+ | `TThread.Synchronize`/`Queue` com método anônimo |
| XE7+ | `TTask.Run` + `TThread.Queue` |

`Application.ProcessMessages` para "não travar a tela" causa reentrância; mova o trabalho para outra thread.

## Alta densidade de tela (DPI)

- Configure Per-Monitor V2 no manifesto (10.3+). Projetos antigos não ganham isso sozinhos.
- Mantenha `Scaled = True` e não reescale de novo o que a VCL já escalou.
- Prefira `Align`, `Anchors` e margens a posições fixas.
- Ícones: `TImageCollection` + `TVirtualImageList` (10.3+) no formulário, não no DataModule.

## Aparência

- VCL Styles a partir do XE2. Em versões anteriores há apenas os temas do Windows.
- `Application.MainFormOnTaskbar` existe a partir do 2007 e muda o comportamento de janelas secundárias; ative com teste.

## Arquitetura em código legado

1. Regra de negócio fora do evento de botão: extraia para uma classe sem `Vcl.*` e cubra com teste.
2. Acesso a dados em DataModule ou repositório, não no formulário.
3. Componentes *data-aware* podem ficar; não os troque sem pedido.

Fontes: [Image Collection e Virtual ImageList](https://docwiki.embarcadero.com/RADStudio/Athens/en/Supporting_high-DPI_images_with_the_Image_Collection_and_Virtual_ImageList_components), [High DPI](https://blogs.embarcadero.com/high-dpi-on-windows-10/).
