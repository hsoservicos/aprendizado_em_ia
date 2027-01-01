# Guia de orquestradores — BMad, bmad-loop, CrewAI e demais

**Atualizado em 2027-01-01.** Serve à manutenção desta base e a projetos novos e legados.
Cada afirmação diz de onde vem: **verificado** (executado), **declarado** (documentação do
fornecedor) ou **não testado**.

## 1. Versões por agente

O **Claude Code é o agente principal** e o único atualizado para o BMad 7.

| | Claude Code | OpenCode e FreeBuff |
|---|---|---|
| BMad | 7.3.0 | 6.12.4 (cópia congelada nesta base) |
| Skills | `.claude/skills/` | `.agents/skills/` |
| Planejamento | iniciativa e *tickets* | `epics.md` e `sprint-status.yaml` |
| Loop sem supervisão | `bmad-loop` | não há |

Verificado: as 15 skills com fluxo do Claude renderizam com o renderizador v7, as 9 de
`.agents/` com o v6, e o OpenCode 2.7.0 carrega a cópia de `.agents/` quando o nome se
repete. Regras para não quebrar a separação: topo do [`AGENTS.md`](../AGENTS.md).

## 2. Qual usar

| Situação | Claude Code | OpenCode / FreeBuff |
|----------|-------------|---------------------|
| Uma tarefa por vez, acompanhando | `/bmad-agent-dev` | `/bmad-build` |
| Muitas tarefas, sem acompanhar | `bmad-loop run` | — |
| Várias tarefas ao mesmo tempo | `bmad-loop` com `[scm] max_parallel` | — |
| Discutir uma decisão com várias visões | `/bmad-party-mode` (conversa, não executa) | idem |
| O **produto** tem agentes de IA | CrewAI | CrewAI |

O questionário (`/bmad-project-profile`, perguntas `C01`–`C03`) faz essa escolha, grava no
perfil do projeto e mostra o roteiro na versão do agente principal.

Regra única: **um loop autônomo por conjunto de tarefas**.

## 3. BMad 7.3.0 no Claude Code

- Entrada: `/bmad`. Planejamento com `bmad-agent-pm`, `bmad-agent-architect` e
  `bmad-agent-po`; implementação com `bmad-agent-dev`.
- `bmad-build` e `bmad-build-auto` estão obsoletos, mas funcionam pelo nome (declarado).
- `epics.md` e `sprint-status.yaml` dão lugar a uma árvore de *tickets* (`tickets.toml`).
- As skills técnicas próprias funcionam com o renderizador novo (verificado). A
  `bmad-angular21` precisou marcar os exemplos com `{{ }}` como texto literal.
- `bmad setup` apaga de `_bmad/scripts/` o que não é da v7 e oferece remover skills que o
  OpenCode usa: responda **não** à remoção e à limpeza v6.

Fontes: <https://github.com/bmad-code-org/BMAD-METHOD/releases> ·
<https://docs.bmad-method.org/start/upgrade-from-v6/>

## 4. bmad-loop

Substitui o Riaworks Waves, que só suporta o BMad 6 e não tem versão nova (o repositório
citado na documentação responde 404).

| Item | Situação |
|------|----------|
| Versão | ramo `main`, commit `1bb0c431bc7c` de 2026-12-15, **não lançado** |
| Por que não a 0.13.2 publicada | ela não tem o modo de *tickets* da v7 (verificado) |
| Modo de *tickets* | declarado **experimental** |
| `validate --probes` e `run --dry-run` | verificados com BMad 7.3.0, em pasta temporária |
| `run` real, com modelo | **não executado** |
| Paralelismo (`max_parallel`) | declarado; não testado |

### Antes de usar

- ⚠️ **As sessões rodam com `--permission-mode bypassPermissions`** (verificado no
  `--dry-run`): executam comandos sem pedir aprovação. Deixe segredos e `sudo` fora do
  alcance. `[adapter] permission_mode = "sandboxed"` restringe; no Linux exige `bubblewrap`
  e `socat` (não testado).
- `[verify] commands` vem **vazio** em `.bmad-loop/policy.toml`: sem preenchê-lo, o
  orquestrador não compila nem testa. Exemplo Lazarus: `["lazbuild projeto.lpi"]`.
- `[scm] isolation` vem `"none"`: trabalha no branch atual.

### Projeto novo (verificado até o `--dry-run`)

```bash
git init
npx bmad-method@7.3.0 install --modules method,bmad-loop --tools claude-code --yes
# no Claude Code: "bmad setup"
uv tool install "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git@1bb0c431bc7c"
bmad-loop init --project . --cli claude   # grava hooks em .claude/settings.json (faça commit)
# no Claude Code, com bmad-agent-po: criar a iniciativa e os tickets
```

Depois: `active_initiative` em `_bmad/custom/config.user.toml`, `[stories] source =
"tickets"` em `.bmad-loop/policy.toml`, `git commit`, `bmad-loop validate --probes` e
`bmad-loop run --dry-run`. Antes do primeiro run real, abra `claude` uma vez no projeto e
aceite a confiança da pasta e os hooks.

### Projeto legado

Para levar esta base a um projeto que já existe, sem sobrescrever nada:
`python3 _bmad-output/scripts/adotar-base.py /caminho/do/projeto --simular` e depois sem
`--simular`.

1. `/bmad-project-profile` e `/bmad-project-context`.
2. Confirme que compila; registre o comportamento atual em testes antes de mudar.
3. `/bmad-code-review` como linha de base.
4. Iniciativa pequena com `bmad-agent-po`.
5. Preencha `[verify] commands`; `validate`; `--dry-run`; comece com um ticket.

Projeto legado que já está no BMad 6: termine o épico antes de migrar, faça `git commit` e
use o guia oficial (`/bmad migrate`), ou continue na v6 com o Waves (pacote em
`_bmad-output/vendor/`).

### Waves (só BMad 6)

Continua vendorizado para projetos na v6 com Claude Code. Não funciona com o OpenCode 2.x:
o adaptador usa a API da versão 1 (`POST /session` responde 405 na 2.7.0), e o
`waves validate` aprova mesmo assim (verificado).

## 5. CrewAI 1.15.56

Framework Python para **construir** agentes: equipes e fluxos. É a versão publicada mais
recente.

**Não há integração com o BMad nesta base.** A documentação anterior citava uma ponte
`BMADBridge` que nunca foi incluída no repositório; o guia
[`crewai-integration-guide.md`](crewai-integration-guide.md) é um esboço de desenho.

| Item | Situação |
|------|----------|
| Criar, instalar e carregar um projeto | verificado (2 agentes, 2 tarefas, sem chamar modelo) |
| Executar uma equipe | não testado: exige chave de API de um provedor, cobrada à parte |
| Python do projeto | `>=3.10,<3.14` (aqui o `uv` usa 3.13; o Python do sistema é 3.14) |

```bash
export CREWAI_DISABLE_TELEMETRY=true OTEL_SDK_DISABLED=true
cd /pasta/fora/desta/base          # o comando cria repositório Git, AGENTS.md e CLAUDE.md próprios
crewai create crew meu-produto --skip-provider --classic
cd meu-produto && crewai install
# chave no .env do projeto (nunca no Git); depois:
crewai run
```

## 6. Outros mecanismos

| Mecanismo | Onde | Observação |
|-----------|------|------------|
| `bmad-build-auto` | todos | uma iteração sem supervisão; é o que o `bmad-loop` executa |
| Subagentes do Superpowers | Claude Code (7.0.2), OpenCode (7.1.0) | planos e investigações paralelas |
| Subagentes e tarefas em segundo plano | Claude Code | nativo; respeita o modo de permissão da sessão |
| FreeBuff | próprio | agente secundário; ver `tools-registry.md` §3.8 (dados) |

## 7. Fontes

Consulta em 2027-01-01.

- BMad: <https://github.com/bmad-code-org/BMAD-METHOD/releases> ·
  <https://docs.bmad-method.org/start/upgrade-from-v6/>
- bmad-loop: <https://github.com/bmad-code-org/bmad-loop> (`docs/tickets-guide.md`)
- CrewAI: <https://pypi.org/project/crewai/> · <https://docs.crewai.com>
- Waves: pacote vendorizado (`_bmad-output/vendor/`), código instalado e execução local
