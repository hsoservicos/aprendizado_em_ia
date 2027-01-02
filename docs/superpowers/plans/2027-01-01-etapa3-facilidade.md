# Etapa 3 (facilidade de uso): plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans (execução na própria sessão).

**Goal:** quem chega instala só o que usa e vê um caso completo antes de começar.

**Spec:** `docs/superpowers/specs/2027-01-01-ferramenta-1-0-design.md`

**Nota:** feita antes da etapa 2, que espera um projeto-piloto.

## Global Constraints

- Sem opções novas, `adotar-base.py` continua copiando tudo, como antes.
- Nunca sobrescrever arquivo do destino.
- O exemplo usa código próprio e não afirma o que um agente responderia.

## Review Focus

- Perfil reduzido com skill que não renderiza por faltar arquivo de outra árvore.
- Atualização (rodar de novo, sem opções) trazendo a árvore que o usuário não quis.
- Documento de exemplo divergir do que os scripts fazem.
- Instalação já feita antes desta versão (sem registro de perfil).
- Windows: caminhos e codificação (o CI cobre).

### Task 1: perfis de instalação

- [ ] Testes em `test_adotar_base.py` (só Claude, só OpenCode, sem extras, renderização das skills
  no projeto adotado, atualização mantém o perfil); ver falhar.
- [ ] `--agente claude|opencode|todos`, `--sem-extras`/`--extras`, registro em
  `licencas-da-base/instalacao.json`.

### Task 2: exemplo do começo ao fim

- [ ] `test_exemplo.py` executa os blocos de `docs/exemplo-de-uso.md`; ver falhar.
- [ ] Escrever o documento e ligar nos README (3 idiomas).

### Task 3: modelos de issue e PR

- [ ] Teste em `test_repositorio.py`; ver falhar; `.github/ISSUE_TEMPLATE/` e modelo de PR.

### Task 4: publicar

- [ ] `CHANGELOG.md`, PR em rascunho, CI nos dois sistemas, tópicos no GitHub.
