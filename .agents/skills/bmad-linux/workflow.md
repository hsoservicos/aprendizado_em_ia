# Workflow: Operações Linux

## Fatos persistentes

{workflow.persistent_facts}

## Fase 1: Reconhecimento
0. Leia `docs/perfil-do-projeto.md`, se existir.
1. Rode o diagnóstico somente leitura e registre distribuição, sessão (local, SSH, contêiner, WSL) e se é produção.
2. Reproduza o problema ou descreva o resultado esperado.

## Fase 2: Plano
1. Liste os comandos, a classe de cada um e a ordem. Consulte a referência do assunto.
2. Simule o que puder: [[bmad-snapshot:references/pacotes.md]], [[bmad-snapshot:references/arquivos-e-permissoes.md]].
3. Defina como desfazer cada mudança.
4. Para comandos privilegiados ou destrutivos, apresente e aguarde aprovação.

## Fase 3: Execução
1. Um comando por vez; leia a saída e o código de retorno antes do próximo.
2. Se o resultado divergir do simulado, pare e relate.

## Fase 4: Verificação e registro
1. Comprove o resultado com um comando de leitura.
2. Confira efeitos colaterais: serviços, portas, disco, reinício pendente.
3. Registre em `docs/operacoes/` e declare o que não foi verificado.
