# Workflow: Serviços e Microsserviços em Object Pascal

## Fatos persistentes

{workflow.persistent_facts}

## Fase 1: Contexto
0. Leia `docs/perfil-do-projeto.md`, se existir.
1. Responda às perguntas da seção 2 da skill, cada uma com evidência (`.dpr`, `.lpr`, `boss.json`, unidade do servidor, implantação existente).
2. Em serviço existente, registre a linha de base antes de mudar: versão do framework, *provider*, *middlewares*, como liga e como desliga.

## Fase 2: Desenho
1. Arquitetura e fronteiras: [[bmad-snapshot:references/arquitetura.md]].
2. Contrato: [[bmad-snapshot:references/api-rest.md]].
3. Ameaças e controles: [[bmad-snapshot:references/seguranca.md]].
4. Descreva o desenho e o que ele não cobre antes de implementar.

## Fase 3: Implementação
1. Horse: [[bmad-snapshot:references/horse.md]] e [[bmad-snapshot:references/middlewares.md]].
2. Dados: [[bmad-snapshot:references/dados.md]].
3. Falhas e diagnóstico: [[bmad-snapshot:references/resiliencia-observabilidade.md]].
4. Integrações de saída: [[bmad-snapshot:references/consumo.md]].
5. Regra de negócio fora do *handler* HTTP, para testar sem servidor.
6. Aplique os padrões de entrega da skill: 3 espaços, fronteiras de exceção, posse de recursos e documentação.

## Fase 4: Verificação
1. Compile para cada plataforma alvo, sem avisos novos.
2. Rode os testes negativos de `references/seguranca.md` contra o serviço em execução.
3. Envie requisições simultâneas e confirme que são atendidas em paralelo.
4. Envie o sinal de parada com uma requisição em andamento e confirme que ela termina.
5. Compile com verificação de vazamento e repita as requisições, inclusive as que falham.

## Fase 5: Implantação
1. Siga [[bmad-snapshot:references/implantacao.md]].
2. Entregue o que foi verificado, o que não foi e por quê.
