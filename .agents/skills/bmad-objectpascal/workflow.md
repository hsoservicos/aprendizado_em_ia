# Workflow: Object Pascal Senior Developer

## Fatos persistentes

{workflow.persistent_facts}

## Fase 1: Contexto
1. Identifique compilador, versão e dialeto. Registre a evidência (arquivo e linha) ou pergunte.
2. Para cada arquivo a editar, registre codificação, BOM e fim de linha. Siga [[bmad-snapshot:references/fontes-e-codificacao.md]].
3. Leia a unit inteira e as units que ela usa no trecho afetado.

## Fase 2: Implementação ou revisão
1. Escolha a sintaxe pela versão alvo: [[bmad-snapshot:references/linguagem-por-versao.md]].
2. Aplique os padrões de [[bmad-snapshot:references/idiomas.md]].
3. Se o código precisa compilar nos dois compiladores, siga [[bmad-snapshot:references/fpc-e-delphi.md]].
4. Em correção de defeito, reproduza a falha antes de corrigir. Use TDD quando houver projeto de testes.

## Fase 3: Verificação
1. Compile com o compilador do projeto. Se ele não existir nesta máquina, diga isso e liste o que ficou sem verificação.
2. Rode os testes existentes.
3. Confira vazamentos (`ReportMemoryLeaksOnShutdown := True` no Delphi 2006+, `-gh` no Free Pascal).
4. Confira a codificação depois da edição e procure `Ã`, `Â` e `U+FFFD` no diff.
5. Relate mudanças, evidências e pendências.
