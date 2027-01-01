# Fontes e codificação

Vale para `.pas`, `.pp`, `.dpr`, `.dpk`, `.inc`, `.dfm`, `.fmx` e `.lfm`.

## O risco

Fontes Delphi antigos costumam estar em ANSI (Windows-1252 no Brasil). Ferramentas de edição de agentes tendem a ler e regravar como UTF-8. O Delphi interpreta um arquivo UTF-8 **sem BOM** como ANSI. O resultado compila, mas `"ação"` aparece como `"aÃ§Ã£o"` na tela, no banco ou no arquivo gerado.

## Antes de editar

```bash
file Unit1.pas                 # ex.: "ISO-8859 text, with CRLF line terminators"
head -c 3 Unit1.pas | od -An -tx1   # "ef bb bf" indica UTF-8 com BOM
```

| Resultado | Como editar |
|-----------|-------------|
| Somente ASCII | Edite normalmente; não introduza acentos sem decidir a codificação |
| UTF-8 com BOM | Edite mantendo o BOM |
| ISO-8859 / Windows-1252 | Converta, edite e converta de volta (abaixo) |
| UTF-8 sem BOM com acentos | Avise o usuário; não "conserte" sem confirmação |

```bash
iconv -f WINDOWS-1252 -t UTF-8 Unit1.pas > Unit1.utf8.pas
# edite Unit1.utf8.pas
iconv -f UTF-8 -t WINDOWS-1252 Unit1.utf8.pas > Unit1.pas && rm Unit1.utf8.pas
```

Se o `iconv` de volta falhar, há um caractere que não existe em Windows-1252. Troque o caractere; não mude a codificação do arquivo em silêncio.

## Depois de editar

1. `file Unit1.pas` precisa informar a mesma codificação e o mesmo fim de linha de antes.
2. `git diff --stat` precisa mostrar só as linhas que você mudou. Arquivo inteiro no diff indica troca de codificação ou de CRLF.
3. Procure `Ã`, `Â` e o caractere de substituição `U+FFFD` no diff.

## Formulários (`.dfm`, `.fmx`, `.lfm`)

- Formulário em texto começa com `object`, `inherited` ou `inline`.
- Formulário binário **não** é editável como texto. Peça a conversão pela IDE ("Text DFM") ou pelo utilitário `convert` do Delphi.
- Texto com acentos costuma aparecer escapado, como `'A'#231#227'o'` para "Ação". Mantenha o formato que o arquivo já usa.
- Toda propriedade, componente ou evento citado no formulário precisa existir na unit correspondente, e vice-versa.

## Git

Para impedir que o Git troque o fim de linha, o projeto pode declarar no `.gitattributes`:

```
*.pas -text
*.dfm -text
*.dpr -text
```

Proponha a mudança; não a aplique sem aprovação, porque ela afeta o repositório inteiro.
