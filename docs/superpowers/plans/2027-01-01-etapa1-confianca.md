# Etapa 1 (confiança e foco): plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans (execução na própria sessão).

**Goal:** deixar a `main` verificável e sem conteúdo quebrado.

**Spec:** `docs/superpowers/specs/2027-01-01-ferramenta-1-0-design.md`

## Global Constraints

- Só componentes livres ou open source, com licença conferida na fonte e registrada em `licencas/`.
- Repositório público: sem dados pessoais, nomes de outros projetos, domínios ou IDs.
- *Actions* fixadas por SHA; token do CI somente leitura.

## Review Focus

- Windows: codificação de console e arquivos, ausência de `sh`/`bash` compatíveis.
- Link ou menção a um documento que mudou de pasta.
- Quem adota a base não deve receber o histórico nem os arquivos de comunidade dela.
- Proteção da `main` não pode impedir o merge de um mantenedor único.
- Alerta de vulnerabilidade se informa ao mantenedor, não se publica.

### Task 1: testes do repositório (vermelho)

- [ ] Criar `_bmad-output/scripts/tests/test_repositorio.py` (sobras do `app/`, documentos de
  comunidade, histórico fora da raiz de `_bmad-output`, links e menções válidos, CI).
- [ ] Rodar e ver falhar.

### Task 2: retirar o `app/` e mover o histórico

- [ ] `git rm` de `app/`, `tests/`, `modules/`, `Dockerfile`, `pyproject.toml`, `.env.example`.
- [ ] `git mv` dos relatórios, registros e documentos do `app/` para `docs/historico/`.
- [ ] Ajustar README (3 idiomas), `AGENTS.md`, `tools-registry.md`, guias e `licencas/README.md`.
- [ ] Testes verdes; commit.

### Task 3: documentos de comunidade

- [ ] `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`; commit.

### Task 4: CI no Linux e no Windows

- [ ] `.github/workflows/testes.yml`; registrar as *actions* em `licencas/README.md`; commit.
- [ ] Abrir PR em rascunho, ler o resultado nos dois sistemas e corrigir as falhas, cada uma com
  teste ou evidência.

### Task 5: configurações no GitHub

- [ ] Alertas do Dependabot; proteção da `main` exigindo os dois jobs do CI e PR.
