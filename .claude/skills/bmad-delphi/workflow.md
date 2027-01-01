# Workflow: Delphi Development & Integration Engineer

## Fatos persistentes

{workflow.persistent_facts}

## Fase 1: Identificação
0. Leia `docs/perfil-do-projeto.md`, se existir.
1. Determine versão, framework, plataformas, terceiros e acesso a dados: [[bmad-snapshot:references/versoes.md]].
2. Registre a evidência de cada resposta. O que faltar, pergunte.
3. Registre a codificação de cada arquivo a editar (skill `bmad-objectpascal`).

## Fase 2: Desenho
1. Escolha a referência pelo assunto:
   - VCL: [[bmad-snapshot:references/vcl.md]]
   - FMX: [[bmad-snapshot:references/fmx.md]]
   - Integração: [[bmad-snapshot:references/integracao.md]]
   - Migração: [[bmad-snapshot:references/modernizacao.md]]
   - Extensão da IDE ou IA: [[bmad-snapshot:references/ide-e-ia.md]]
   - Serviço ou API REST: skill `bmad-pascal-services`
   - *Threads*, paralelismo, processos: [[bmad-snapshot:references/paralelismo.md]]
   - Exceções e vazamentos: [[bmad-snapshot:references/falhas-e-vazamentos.md]]
2. Confirme que cada API proposta existe na versão alvo. Na dúvida, procure o símbolo no `source` da instalação ou no DocWiki da versão.
3. Descreva o impacto em formulários, pacotes e banco antes de alterar.

## Fase 3: Implementação
1. Mude o mínimo necessário. Código novo usa 3 espaços; em unit existente, siga o recuo do arquivo.
2. Separe regra de negócio de formulário quando o pedido permitir, para poder testar.

## Fase 4: Verificação
1. Siga [[bmad-snapshot:references/build-e-testes.md]].
2. Sem compilador Delphi, entregue a lista do que precisa ser compilado e testado, com os comandos.
3. Confira codificação, fim de linha e consistência formulário ↔ unit.
4. Confira caminhos de erro e vazamentos; documente a entrega em `docs/`.
5. Relate mudanças, evidências e pendências.
