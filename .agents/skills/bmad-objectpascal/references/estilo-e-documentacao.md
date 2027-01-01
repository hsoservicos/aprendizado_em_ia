# Estilo e documentação

## Indentação: 3 espaços

Regra do projeto para todo código Object Pascal novo: aplicações, units, formulários com código, testes, scripts e exemplos em documentação.

- **3 espaços por nível**, sem tabulação.
- Linha de continuação: mais 3 espaços.
- `begin` e `end` em linha própria, alinhados à instrução que os abre.

```pascal
program Estilo;
{$IFDEF FPC}{$MODE DELPHI}{$ENDIF}
{$IFDEF MSWINDOWS}{$APPTYPE CONSOLE}{$ENDIF}

procedure Saudar(AVezes: Integer);
var
   I: Integer;
begin
   for I := 1 to AVezes do
      if I = 1 then
         Writeln('primeira')
      else
      begin
         Writeln('outra ',
            I);
      end;
end;

begin
   Saudar(2);
end.
```

**Código que já existe com outro recuo:** não reformate a unit dentro de uma correção. O diferencial ficaria ilegível e o histórico se perderia. Escreva units novas com 3 espaços; nas antigas, siga o recuo do arquivo. Converter é uma tarefa própria, em *commit* separado, quando o perfil do projeto (`docs/perfil-do-projeto.md`) ou a pessoa pedir.

### Configuração

| Onde | Ajuste |
|------|--------|
| Delphi | *Tools > Options > Editor > Language*, linguagem Delphi: *Block indent* = 3, sem *Use tab character*. O formatador usa esses valores |
| Lazarus | *Tools > Options > Editor > Tab and Indent*: *Block indent (spaces)* 3 e *Tabs to spaces* |
| Outros editores | `.editorconfig` na raiz do repositório (a IDE do Delphi pode ignorá-lo) |

## Nomes

Prefixos `T` (tipo), `I` (interface), `E` (exceção), `F` (campo), `A` (parâmetro). Nomes dizem o que a coisa é no domínio. Siga o idioma que o projeto já usa.

## Documentação: parte da entrega

Quem chega depois precisa entender **o que** foi feito, **por que** e **como conferir**. Registre durante o trabalho, não no fim.

| Registro | Onde | Quando |
|----------|------|--------|
| Comentário XML `///` | Na declaração | Toda classe, método e propriedade públicos |
| Comentário de intenção | No ponto | O código sozinho não explica o porquê |
| Decisão | `docs/decisoes/AAAA-MM-DD-titulo.md` | Escolha difícil de reverter |
| Diário de desenvolvimento | `docs/registro-de-desenvolvimento.md` | A cada entrega |
| Falha | `docs/falhas/AAAA-MM-DD-titulo.md` | Defeito relevante (ver `excecoes-e-vazamentos.md`) |

O perfil do projeto pode definir outros locais; ele tem prioridade.

Comentário XML (aproveitado pelo *Help Insight* do Delphi):

```pascal
/// <summary>Reserva o estoque dos itens do pedido.</summary>
/// <param name="APedido">Pedido já validado.</param>
/// <returns>Número da reserva.</returns>
/// <exception cref="EEstoqueInsuficiente">Algum item não tem saldo.</exception>
/// <remarks>Deve ser chamado dentro de uma transação.</remarks>
function Reservar(const APedido: TPedido): Integer;
```

Modelo de decisão:

```text
Título e data
Contexto:      o problema e as restrições
Decisão:
Alternativas:  o que foi descartado e por quê
Consequências: o que fica mais fácil, o que fica mais difícil
```

Modelo de entrada no diário:

```text
Data e o que foi entregue
Por quê
Como usar e como testar
O que não foi verificado
O que aprendemos
```

Não registre segredo, credencial nem dado pessoal em nenhum desses arquivos.
