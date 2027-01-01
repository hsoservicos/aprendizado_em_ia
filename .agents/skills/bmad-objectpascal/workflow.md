# Workflow: Object Pascal Senior Developer

## Fatos persistentes

{workflow.persistent_facts}

## Fase 1: Contexto
0. Leia `docs/perfil-do-projeto.md`, se existir.
1. Identifique compilador, versão e dialeto. Registre a evidência (arquivo e linha) ou pergunte. Projeto novo sem definição: Lazarus com FPC, em [[bmad-snapshot:references/lazarus.md]].
2. Para cada arquivo a editar, registre codificação, BOM e fim de linha. Siga [[bmad-snapshot:references/fontes-e-codificacao.md]].
3. Leia a unit inteira e as units que ela usa no trecho afetado.

## Fase 2: Implementação ou revisão
1. Escolha a sintaxe pela versão alvo: [[bmad-snapshot:references/linguagem-por-versao.md]].
2. Aplique os padrões de [[bmad-snapshot:references/idiomas.md]].
3. Se o código precisa compilar nos dois compiladores, siga [[bmad-snapshot:references/fpc-e-delphi.md]].
4. Em correção de defeito, reproduza a falha antes de corrigir. Use TDD quando houver projeto de testes.
5. Defina fronteiras de exceção e donos dos recursos: [[bmad-snapshot:references/excecoes-e-vazamentos.md]].
6. Se houver *threads* ou processos: [[bmad-snapshot:references/concorrencia.md]].
7. Escreva com 3 espaços e documente: [[bmad-snapshot:references/estilo-e-documentacao.md]].

## Fase 3: Verificação
1. Compile com o compilador do projeto. Se ele não existir nesta máquina, diga isso e liste o que ficou sem verificação.
2. Rode os testes existentes.
3. Confira vazamentos (`ReportMemoryLeaksOnShutdown := True` no Delphi 2006+, `-gh` no Free Pascal).
4. Confira a codificação depois da edição e procure `Ã`, `Â` e `U+FFFD` no diff.
5. Atualize o diário, as decisões e os registros de falha em `docs/`.
6. Relate mudanças, evidências e pendências.
