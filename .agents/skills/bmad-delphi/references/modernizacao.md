# Modernização de projetos legados

Faça uma etapa por vez, cada uma com build e testes verdes antes da seguinte.

| # | Etapa | Pronto quando |
|---|-------|---------------|
| 0 | Linha de base: compilar a versão **atual** e registrar o comportamento | Build reproduzível a partir do repositório |
| 1 | Inventário: componentes, pacotes, DLLs, banco, fontes disponíveis | Cada dependência tem caminho para a versão alvo. DCU sem fonte bloqueia |
| 2 | Testes nas regras críticas, ainda na versão antiga | Há testes de caracterização |
| 3 | Win32 Unicode na versão alvo | Compila sem avisos de conversão implícita não analisados |
| 4 | Acesso a dados (BDE → FireDAC) | Consultas comparadas com a base de referência |
| 5 | Win64 | Ponteiros, DLLs e `Extended` revisados |
| 6 | Interface: DPI, estilos | Telas conferidas em 100%, 150% e 200% |
| 7 | FMX ou mobile, se pedido | Projeto de interface novo, reaproveitando as units de negócio |

## Unicode (de antes do 2009)

- `string`, `Char` e `PChar` passam a 2 bytes.
- Revise `Move`, `FillChar`, `GetMem`, streams e arquivos binários: conte bytes com `SizeOf(Char)`.
- Protocolos, arquivos e DLLs ANSI: declare `AnsiString`, `AnsiChar`, `PAnsiChar` ou `TEncoding`.
- `C in ['a'..'z']` vira `CharInSet(C, ['a'..'z'])`.
- Registros gravados em disco com `string[N]` continuam ANSI; `array[0..N] of Char` dobra de tamanho.

## Nomes de unit (XE2+)

`SysUtils` pode continuar curto se *Unit scope names* incluir `System`, `Vcl`, `Winapi`. Renomear é opcional e separado da migração.

## BDE → FireDAC

| BDE | FireDAC |
|-----|---------|
| `TSession` | `TFDManager` |
| `TDatabase` | `TFDConnection` |
| `TQuery` | `TFDQuery` |
| `TTable` | `TFDTable` |
| `TStoredProc` | `TFDStoredProc` |

Aliases, `RequestLive`, `CachedUpdates` e tabelas Paradox/dBase não têm troca automática. Há o utilitário *reFind* para a conversão textual; revise o resultado.

## VCL → FMX

Não existe conversão automática confiável. Formulários são refeitos; o que se reaproveita são units sem dependência de `Vcl.*` ou `Winapi.*`. Extraia-as primeiro.

## Riscos a informar ao usuário

Componentes sem sucessor, licença da edição alvo, relatórios (QuickReport, Rave), impressão fiscal e DLLs de fabricantes só em 32 bits.
