---
name: bmad-project-profile
description: Use when starting a new project or adopting a legacy codebase after installing or activating this base in it, when docs/perfil-do-projeto.md is missing, pending or outdated, or when someone asks which specialists (agents) to use for the work.
---

# Perfil do projeto

Questionário que registra, em `docs/perfil-do-projeto.md`, as definições de um projeto novo ou legado e indica os especialistas para elaborá-lo. Os outros especialistas leem esse arquivo antes de trabalhar.

As perguntas e as regras de indicação estão em `references/perguntas.toml`. Leia o arquivo inteiro antes de começar: `[[pergunta]]` diz o que perguntar, `[[especialista]]` diz quem indicar, `[[orquestrador]]` como executar e `[[aviso]]` o que não funciona junto. Em todos, `se` exige que ao menos um par case e `e` exige todos.

## Regras

| Regra | Forma correta |
|-------|---------------|
| Só o perfil é gravado | Nunca altere `AGENTS.md`, `CLAUDE.md` nem a configuração do BMAD |
| Nada inventado | Sem resposta, grave `_pendente_` |
| Origem declarada | `_(usuário)_`, `_(evidência)_` ou `_(padrão)_` |
| Sem dado sensível | Nunca grave segredo, senha, token ou dado pessoal; registre onde ficam |
| Confirmação | `**Situação:** confirmado` só depois de a pessoa confirmar e sem essencial pendente |

## Como conduzir

1. **Perfil existe?** Se sim, atualize: pergunte só o que está pendente ou mudou e preserve o resto, inclusive o que a pessoa escreveu à mão.
2. **Projeto novo ou legado?** Havendo código, examine antes de perguntar: arquivos de projeto, linguagens, IDE, indentação, codificação e fim de linha. Mostre o que achou como sugestão (`evidencia`).
3. **Uma pergunta por vez**, na ordem do arquivo, as essenciais primeiro se a pessoa tiver pouco tempo. Pule as que têm `quando`, `pascal` ou `se` que não se aplicam. Se perguntarem o porquê, use o campo `porque`.
4. **Object Pascal:** a base padrão é o **Lazarus** (lazarus-ide.org) com Free Pascal. Delphi quando o código já é Delphi, quando a pessoa escolher ou quando um requisito exigir (diga qual). Nunca converta um projeto de um para o outro sem decisão registrada.
5. **Indique os especialistas** pelas regras `[[especialista]]`, em três tabelas (tecnologia, apoio no ciclo e suporte operacional) seguidas do roteiro. Diga por que cada um entrou. Acrescente o que as respostas revelarem e as regras não preveem, marcando como sua recomendação.
6. **Indique a orquestração** pelas regras `[[orquestrador]]` e mostre todos os `[[aviso]]` que casarem, logo após as tabelas de especialistas. Não indique execução sem supervisão que `C03` não autorize.
7. **Mostre o resumo, peça confirmação e grave.**

## Formato do perfil

````markdown
# Perfil do projeto

- **Situação:** pendente
- **Atualizado em:** AAAA-MM-DD

## Identificação

- `P01` **O projeto é novo ou legado?** → legado _(evidência)_
- `P02` **Qual o nome do projeto?** → _pendente_

## Especialistas e próximos passos

### Especialistas de tecnologia

| Especialista | Usar para | Indicado porque |
|---|---|---|

### Apoio no ciclo

### Suporte operacional

### Orquestração

| Orquestrador | Usar para | Indicado porque |
|---|---|---|

### Roteiro
````

Mantenha o formato das linhas: o script lê o arquivo por ele.

## No terminal, sem IA

```bash
python3 _bmad-output/scripts/project-init-questionnaire.py                   # perfil novo
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial       # só o indispensável
python3 _bmad-output/scripts/project-init-questionnaire.py --atualizar       # completar
python3 _bmad-output/scripts/project-init-questionnaire.py --especialistas   # quem usar
python3 _bmad-output/scripts/project-init-questionnaire.py --validar         # está pronto?
```
