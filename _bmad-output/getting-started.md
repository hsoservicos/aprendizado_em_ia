# Primeiros Passos — Onboarding do Repositório

> ⚠️ **Os comandos BMad deste documento são os da v6 (6.12.4)**, usados por OpenCode e
> FreeBuff. No Claude Code (BMad 7.3.0) use a tabela de equivalência no topo do
> [`AGENTS.md`](../AGENTS.md) e **não rode o instalador da v6 nesta base**.

**Versão**: 1.1.0
**Data**: 2026-10-07
**Autor**: Hsantos
**Público-alvo**: Membro da equipe que vai usar este repositório para **implementar um projeto novo** ou **modernizar/atualizar um projeto legado**.

---

## Para que serve este guia

Este é o **ponto de entrada único**. Ele coloca você do zero até a primeira tarefa
produtiva, seja qual for a trilha:

| Trilha | Quando usar | Vai para |
|--------|-------------|----------|
| **A — Projeto Novo (Greenfield)** | Não existe código ainda; ideia/produto a ser criado | [Trilha A](#trilha-a--projeto-novo-greenfield) |
| **B — Projeto Legado (Brownfield)** | Já existe uma base de código a ser modernizada, corrigida ou estendida | [Trilha B](#trilha-b--projeto-legado-brownfield) |

Os dois **agentes de codificação** — **OpenCode** e **Claude Code** — são
equivalentes: todo comando `/bmad-*`, toda skill e toda ferramenta funcionam
igual nos dois. Escolha um e siga.

> **Ordem obrigatória:** faça os **Passos 0 a 5** uma única vez. Só depois entre
> na Trilha A ou B. Não pule fases.

> **Precisa do passo a passo detalhado, explicado sem jargão?** Depois do
> pré-flight, use o **Manual de Implementação**:
> **`_bmad-output/implementation-playbook.md`** — conceitos, comandos exatos,
> entradas/saídas esperadas, Definition of Done e FAQ, para **qualquer nível de
> conhecimento**, cobrindo projeto novo (Parte A) e legado (Parte B).

---

## Passo 0 — Pré-requisitos da máquina

Ambiente exigido (instale o que faltar — o script automatizado faz tudo):

| Ferramenta | Versão | Verificar |
|------------|--------|-----------|
| Node.js | >= 20.12 | `node --version` |
| Python | >= 3.12 | `python3 --version` |
| uv | >= 0.12 | `uv --version` |
| Git | >= 2.30 | `git --version` |
| GitHub CLI (`gh`) | qualquer | `gh --version` |
| ripgrep (`rg`) | >= 14.0 | `rg --version` |
| RTK | >= 0.47 | `rtk --version` |
| CrewAI | >= 1.15 (opcional) | `crewai version` |
| Agente | OpenCode >= 1.18 **e/ou** Claude Code >= 2.1 | `opencode --version` / `claude --version` |
| Superpowers | >= 6.4 (plugin — sem binário próprio) | `claude plugin list` / `cat .opencode/opencode.json` |
| tmux | >= 3.2 (exigido pelo Riaworks Waves para abrir sessões do Claude) | `tmux -V` |
| Riaworks Waves | 3.6.12.4 (instalado no Passo 2.6) | `waves --version` |

**Setup automatizado (recomendado):**

```bash
# Linux (Ubuntu/Debian)
chmod +x _bmad-output/scripts/install-linux.sh
./_bmad-output/scripts/install-linux.sh --project-dir "$PWD"

# Windows (PowerShell como Administrador)
powershell -ExecutionPolicy Bypass -File _bmad-output/scripts/install-windows.ps1 -ProjectDir "C:\projetos\app"
```

O script instala toolchain + os dois agentes, roda `npx bmad-method@6.12.4 install` e
conecta o RTK aos dois agentes. Setup manual detalhado:
**`_bmad-output/project-replication-guide.md`**.

---

## Passo 1 — Obter o repositório

```bash
# Novo projeto a partir deste material
git clone https://github.com/hsoservicos/aprendizado_em_ia.git meu-projeto
cd meu-projeto

# OU, projeto legado: adicione este material ao repo existente
# (copie _bmad/, .agents/, .claude/, .opencode/, AGENTS.md, CLAUDE.md
#  .editorconfig e _bmad-output/scripts/, depois rode `npx bmad-method@6.12.4 install`
#  e, em seguida, restaure as skills próprias: ver AGENTS.md, seção Impeccable)
```

Crie uma branch de trabalho antes de qualquer alteração:

```bash
git checkout -b feat/onboarding-setup
```

---

## Passo 2 — Instalar / atualizar o BMAD

```bash
npx bmad-method@6.12.4 install
```

Detecta instalação existente e oferece update. Regenera as duas árvores de skills
(`.agents/skills/` e `.claude/skills/`) e os comandos do OpenCode.

### Passo 2.5 — Instalar Impeccable e Superpowers

```bash
# Impeccable (design + detector de UI)
npx impeccable install -y --providers=claude,opencode --scope=project
cp -r .opencode/skills/impeccable .agents/skills/impeccable

# Superpowers (metodologia de engenharia)
opencode plugin superpowers@git+https://github.com/obra/superpowers.git
claude plugin install superpowers@claude-plugins-official
```

> **Nota:** Superpowers fica no plugin cache, nunca em `.agents/skills/` — o
> instalador do BMAD apaga pastas fora do manifesto.

### Passo 2.6 — Instalar Riaworks Waves (loop de build autônomo + paralelismo por épico)

O bundle de instalação está **vendorizado no repositório** (não existe pacote no PyPI):
`_bmad-output/vendor/riaworks-waves-3.6.12.4-linux/` — wheel, `install.sh`, manuais em
PT-BR (`manuais/01-MANUAL-INSTALACAO-BMAD-E-WAVES.md`, `02-MANUAL-USO-WAVES.md`) e docs.

```bash
# 1) pré-requisito de execução (uma vez por máquina; Linux/WSL)
sudo apt install -y tmux libnotify-bin

# 2) nível máquina (comando `waves` no env do uv) + nível projeto (skills, hooks, policy)
#    Os hooks em .claude/settings.json são registrados com caminho ABSOLUTO do `waves`
#    desta máquina — por isso cada colaborador precisa rodar o init na sua: ele substitui
#    o caminho antigo (`waves validate` acusa `hooks.relay-stale` enquanto não rodar).
sh _bmad-output/vendor/riaworks-waves-3.6.12.4-linux/install.sh \
  --project "$PWD" --cli claude --cli opencode --no-bootstrap

# 3) espelhar as skills waves-* para a árvore do OpenCode (paridade) e conferir
for s in .claude/skills/waves-*; do rm -rf ".agents/skills/$(basename "$s")"; cp -r "$s" .agents/skills/; done
waves validate        # esperado: tudo ok, exceto `sprint status file not found` antes do planejamento
```

> **Nunca** use `install.sh --via-bmad` neste repo: ele roda o instalador do BMAD, que
> apaga as skills custom e o Impeccable. As entradas do `/bmad-help` já estão em
> `_bmad/_config/bmad-help.csv`. Antes do primeiro `waves run`: abra `claude` uma vez no
> projeto (aceitar trust + hooks) e, para OpenCode, `opencode auth login`.

---

## Passo 3 — Verificar toolchain + os dois agentes + RTK

```bash
# Toolchain
node --version && python3 --version && uv --version && git --version \
  && rg --version | head -1 && rtk --version && gh --version | head -1

# Agentes
opencode --version ; claude --version

# Skills idênticas nos dois agentes
diff -rq .agents/skills .claude/skills && echo "OK: árvores idênticas"

# RTK conectado aos dois agentes
rtk init --show
#   esperado: [ok] OpenCode: plugin installed
#             [ok] settings.json: RTK hook configured   (global)
#   + o repo já traz o hook de projeto em .claude/settings.json

# Se algo faltar, conecte o RTK aos dois de uma vez (uma vez por máquina):
rtk init -g --auto-patch          # hook global do Claude Code
rtk init -g --auto-patch --opencode  # plugin do OpenCode

# Superpowers (metodologia de engenharia) — plugin nos dois agentes
claude plugin list | grep -i superpowers   # esperado: superpowers@claude-plugins-official
cat .opencode/opencode.json                # esperado: superpowers@git+.../obra/superpowers.git

# Impeccable (design + detector) — CLI + hooks
npx impeccable detect --version            # CLI respondendo
test -f .claude/settings.local.json && echo "OK: hooks Impeccable"

# Riaworks Waves — tool + hooks + skills nos dois agentes
waves --version                            # esperado: waves 3.6.12.4
tmux -V                                    # esperado: tmux 3.x
waves validate                             # `hooks registered for claude`, `bundled skills up to date: 11`
```

Checklist rápido: **`_bmad-output/scripts/installation-validation-report.md`**.

---

## Passo 4 — Configurar o projeto

Edite os overrides (o `_bmad/config.toml` é gerado pelo instalador — **não edite**):

**`_bmad/custom/config.toml`** — configuração da equipe, **commitada**:

```toml
[core]
project_name = "meu-projeto"
document_output_language = "Português do Brasil"   # ou "English"
output_folder = "_bmad-output"
```

**`_bmad/config.user.toml`** — pessoal, **no gitignore**:

```toml
[core]
user_name = "SeuNome"
communication_language = "Português do Brasil"

[modules.bmm]
user_skill_level = "intermediate"   # beginner | intermediate | advanced
```

Configure as chaves de API do agente (Anthropic / OpenAI conforme o uso) e
confirme o idioma de comunicação.

---

### Dúvida ou problema no terminal?

Rode o diagnóstico, que só lê, e chame o especialista do seu sistema:

```bash
bash _bmad-output/scripts/diagnostico-linux.sh      # depois: /bmad-agent-linux
```

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File _bmad-output\scripts\diagnostico-windows.ps1   # depois: /bmad-agent-windows
```

A saída tem dados do terminal: não a publique.

---

> Qual orquestrador usar e o que funciona em cada agente:
> [`orchestrators-guide.md`](orchestrators-guide.md).

## Passo 5 — Registrar o perfil do projeto (novo ou legado)

O perfil é a referência do projeto: o que será feito, em que tecnologia, com quais
cuidados e **quais especialistas usar**. Os agentes o leem antes de trabalhar.
Duas formas, mesmo resultado (`docs/perfil-do-projeto.md`):

```bash
# dentro do agente: examina o código, pergunta uma coisa de cada vez
/bmad-project-profile

# no terminal, sem IA (Python >= 3.12; no Windows use `python`)
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial   # só o indispensável
python3 _bmad-output/scripts/project-init-questionnaire.py --atualizar   # completar depois
python3 _bmad-output/scripts/project-init-questionnaire.py --especialistas
python3 _bmad-output/scripts/project-init-questionnaire.py --validar     # pronto para começar?
```

Serve para projeto **novo** e **legado**. Só grava o perfil: não altera `AGENTS.md`,
`CLAUDE.md` nem a configuração. `?` explica a pergunta; o que ficar sem resposta
fica `pendente`. Não registre senha, token nem dado pessoal. Com outro diretório,
use `--project-root <caminho>`.

Para **Object Pascal**, a base padrão é o [Lazarus](https://www.lazarus-ide.org/)
com Free Pascal (no Ubuntu: `sudo apt install lazarus`).

> Projeto novo a partir de um clone desta base: `app/` e `coolify-tg-relay/` são
> aplicações da própria base. Remova-as antes, para o questionário não sugerir
> "legado".

---

## Passo 6 — Escolher o agente e abrir

```bash
opencode      # OU
claude
```

Dentro do agente, o **primeiro comando é sempre**:

```
/bmad-help
```

Ele lê o estado atual do repositório e recomenda o próximo passo. A partir daqui,
siga a trilha correspondente.

---

## Trilha A — Projeto Novo (Greenfield)

Você tem uma ideia e nenhum código. Siga o **ciclo de vida de 5 fases**:

| # | Fase | Skills | Saída |
|---|------|--------|-------|
| 1 | **Clarify** | `/bmad-help` → `/bmad-brainstorming` → `/bmad-forge-idea` | Ideia validada |
| 2 | **Plan** | `/bmad-create-prd` → `/bmad-architecture` → `/bmad-ux` → `/bmad-create-epics-and-stories` | PRD + Arquitetura + UX + Stories |
| 3 | **Build** | `/bmad-sprint-planning` → `/bmad-build` (uma story por vez) | Código funcionando |
| 4 | **Review** | `/bmad-code-review` → `/bmad-qa-generate-e2e-tests` | Código validado |
| 5 | **Learn** | `/bmad-retrospective` → deploy (Coolify) | Lições + Produção |

**Superpowers por fase** (disciplina de engenharia que acompanha cada fase):

| Fase | Skill Superpowers |
|------|-------------------|
| 1 Clarify | `brainstorming` |
| 2 Plan | `writing-plans` |
| 3 Build | `test-driven-development` + `verification-before-completion` |
| 4 Review | `requesting-code-review` / `receiving-code-review` |
| 5 Learn | `finishing-a-development-branch` |

**Mudanças pequenas** podem ir direto para `/bmad-build`.

📖 **Passo a passo detalhado, sem jargão, com exemplos e checklists de qualidade:**
**`_bmad-output/implementation-playbook.md`** → Parte A.
Referência de operação e rotina diária: **`_bmad-output/bmad-project-lifecycle-guide.md`**.

---

## Trilha B — Projeto Legado (Brownfield)

Já existe código. **Antes de modernizar, capture o contexto** — nunca comece a
alterar às cegas.

### B.1 — Linha de base segura

```bash
git status                       # árvore limpa
git checkout -b feat/modernizacao
```

### B.2 — Capturar o contexto do repositório legado

```
/bmad-project-context
```

Audita/gera o bloco de instruções do repo (`AGENTS.md` / `CLAUDE.md`): stack,
comandos de build/test, convenções, e registra "pitfalls" observados. É o que faz
os agentes trabalharem bem num código que eles não conhecem.
> Alias: `bmad-document-project`.

### B.3 — Diagnóstico de qualidade da base atual

```
/bmad-code-review
```

Gera uma linha de base de bugs e dívida técnica **antes** de mexer. Repita depois
de cada bloco de modernização para medir o progresso.

### B.4 — Enquadrar o trabalho

| Situação | Caminho |
|----------|---------|
| Correção/ajuste pontual | direto `/bmad-build` |
| Feature nova sobre o legado | `/bmad-create-prd` (escopo) → `/bmad-architecture` (só o delta) → `/bmad-create-epics-and-stories` → `/bmad-build` |
| Migração de stack (Docker, Python 3.14, PHP 8.4, PostgreSQL 18) | `/bmad-agent-docker` / `/bmad-agent-python314` / `/bmad-agent-php84` / `/bmad-agent-postgres18` para decidir, depois `/bmad-build` |
| Mudança de rumo no meio do sprint | `/bmad-correct-course` |

### B.5 — Modernizar em ciclos curtos

```
Selecionar escopo → /bmad-build → /bmad-code-review → commit → repetir
```

Uma unidade de mudança por vez. Cada commit referencia a story/issue.
Ao fechar um épico: `/bmad-retrospective`.

**Superpowers por etapa** (disciplina de engenharia no legado):

| Etapa | Skill Superpowers |
|-------|-------------------|
| B.1 Linha de base | `using-git-worktrees` |
| B.2 Contexto do legado | `writing-plans` |
| B.3 Diagnóstico | `systematic-debugging` |
| B.4 Enquadramento | `subagent-driven-development` (alternativa ao `bmad-build-auto`) |
| B.5 Ciclos curtos | `test-driven-development` + `verification-before-completion` |

📖 **Passo a passo detalhado do trabalho em legado** (mapear, diagnosticar,
estratégia por incremento, testes de caracterização, ciclos curtos):
**`_bmad-output/implementation-playbook.md`** → Parte B. As Fases 2–5 do
`bmad-project-lifecycle-guide.md` valem para features maiores em legado.

---

## Checklist de Onboarding (copie e marque)

```
Pré-flight (uma vez)
[ ] Passo 0  Pré-requisitos instalados (node, python, uv, git, gh, rg, rtk)
[ ] Passo 1  Repositório clonado/integrado + branch de trabalho criada
[ ] Passo 2  npx bmad-method@6.12.4 install executado
[ ] Passo 2.5 Impeccable instalado (skill + hooks) e espelhado em .agents/skills
[ ] Passo 2.5 Superpowers instalado (plugin OpenCode .opencode/opencode.json + plugin Claude)
[ ] Passo 2.5 Superpowers telemetry OFF (SUPERPOWERS_DISABLE_TELEMETRY=1)
[ ] Passo 2.6 tmux instalado + Riaworks Waves (install.sh do vendor) + waves-* espelhadas em .agents/skills
[ ] Passo 2.6 waves validate sem FAIL (exceto sprint-status antes do planejamento)
[ ] Passo 3  diff .agents/skills .claude/skills == idêntico
[ ] Passo 3  rtk init --show → OpenCode plugin + Claude hook OK
[ ] Passo 4  _bmad/custom/config.toml (projeto) e config.user.toml (pessoal) ajustados
[ ] Passo 4  Chaves de API do agente configuradas
[ ] Passo 5  Perfil do projeto registrado (/bmad-project-profile) e confirmado
[ ] Passo 6  Agente aberto (opencode | claude) e /bmad-help executado

Trilha A — Novo projeto
[ ] Fase 1 Clarify concluída (ideia validada)
[ ] Fase 2 Plan concluída (PRD + Arquitetura + UX + Stories)
[ ] Fase 3 Build — stories implementadas uma a uma
[ ] Fase 4 Review — code review + testes E2E
[ ] Fase 5 Learn — retrospectiva + deploy

Trilha B — Projeto legado
[ ] B.1 Linha de base git limpa + branch
[ ] B.2 /bmad-project-context executado (AGENTS.md/CLAUDE.md do legado gerado)
[ ] B.3 /bmad-code-review — linha de base de qualidade registrada
[ ] B.4 Trabalho enquadrado (pontual | feature | migração | correct-course)
[ ] B.5 Modernização em ciclos curtos build → review → commit
```

---

## Referências

| Documento | Localização | Para quê |
|-----------|-------------|----------|
| **Este guia** | `_bmad-output/getting-started.md` | Primeiros passos (você está aqui) |
| **Migração OpenCode v1→v2** | `_bmad-output/opencode-v1-v2-migration.md` | Continuidade entre terminais v1 e v2 |
| **Questionário do perfil** | `_bmad-output/scripts/project-init-questionnaire.py` ou `/bmad-project-profile` | Definições do projeto novo ou legado e especialistas a usar |
| **Manual de Implementação** | `_bmad-output/implementation-playbook.md` | Passo a passo detalhado e sem jargão — Parte A (novo) e Parte B (legado) |
| Guia de Replicação | `_bmad-output/project-replication-guide.md` | Preparar a máquina em detalhe |
| Ciclo de Vida (5 fases) | `_bmad-output/bmad-project-lifecycle-guide.md` | Referência de operação e rotina diária |
| Registro de Ferramentas | `_bmad-output/tools-registry.md` | Inventário de tudo que está instalado |
| Integração RTK | `_bmad-output/rtk-installation-guide.md` | RTK nos dois agentes |
| Instruções do projeto | `AGENTS.md` (OpenCode) / `CLAUDE.md` (Claude Code) | Contrato dos agentes |
| Scripts de instalação | `_bmad-output/scripts/README.md` | Automação Linux/Windows |
| Deploy | `_bmad-output/coolify-deploy-guide.md` | Entrega em produção |
| Guia de Instalação da Toolchain | `_bmad-output/toolchain-installation-guide.md` | Instalar/ativar/usar BMAD + Impeccable + Superpowers |
| Estudo do Superpowers | `_bmad-output/superpowers-study-2026-10-07.md` | Estudo/auditoria do obra/superpowers |
| Riaworks Waves — instalação e uso | `_bmad-output/vendor/riaworks-waves-3.6.12.4-linux/manuais/` | Manuais PT-BR (instalação + uso do loop e das ondas) |

---

**Próximo passo:** conclua os Passos 0–5, depois abra o agente e execute `/bmad-help`.
