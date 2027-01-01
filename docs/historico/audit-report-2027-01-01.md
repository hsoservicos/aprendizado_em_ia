# Relatório de Auditoria Completa — 2027-01-01

**Escopo**: repositório `aprendizado_em_ia` (commit `d2d04aa`, branch `main`), a aplicação
`coolify-tg-relay` e as ferramentas desta máquina que o projeto usa.
**Executado por**: Claude Code (Claude Sonnet 5.6).
**Alterações aplicadas**: nenhuma em ferramentas ou código. Apenas este relatório, o plano
([`update-plan-2027-01-01.md`](update-plan-2027-01-01.md)) e uma nota no `tools-registry.md`.

---

> **Correção (2027-01-01):** as seções 1 a 8 descrevem `d2d04aa`, que estava 3 commits atrás da
> `main` remota (`fb779f6`). A segunda aplicação e os achados dela estão na **seção 9**.

## 1. Resumo executivo

| # | Achado | Severidade | Plano |
|---|--------|------------|-------|
| 1 | Há itens de segurança da máquina que exigem ação; estão no anexo privado, fora do git | **Crítica** | A0 |
| 2 | Relay: erro de rede deixa notificações presas em `processing`; já ocorreu 3 vezes em produção | **Alta** | B1 |
| 3 | Relay: não há `.env` em disco; os segredos só existem no contêiner em execução | **Alta** | A1 |
| 4 | MCP `rea` não conecta: a config aponta para um caminho do cache do `npx` que não existe mais | Alta | B2 |
| 5 | Repositório apt do Docker desativado desde a troca de versão do Ubuntu; o Docker não atualiza | Alta | B3 |
| 6 | Documentação aponta para `/home/hsantos/app`, que não existe; o relay foi implantado de lá | Alta | E1 |
| 7 | Hooks do Impeccable documentados como ativos, mas ausentes nesta máquina | Média | C6 |
| 8 | BMAD 7.3.0 disponível, mas o Riaworks Waves exige BMAD `< 7` | Decisão | D1 |
| 9 | Node 24.22.2 tem duas releases de segurança posteriores na mesma linha (até 24.24.0) | Média | C1 |
| 10 | Scripts de instalação fixam versões antigas (BMAD 6.11.0, uv 0.12.9, RTK 0.47.0) | Média | E3 |
| 11 | Repositório público sem proteção de branch, sem CI e com Dependabot desativado | Média | E5 |

## 2. Método

- Leitura de instruções, configs, registro de ferramentas e auditorias anteriores.
- Versões instaladas lidas dos próprios binários; versões disponíveis consultadas em npm, PyPI,
  nodejs.org, releases do GitHub e `apt list` (consulta em 2027-01-01).
- Relay: `pytest`, `ruff check`, `ruff format --check`, suíte repetida com dependências
  atualizadas, revisão manual do código e análise dos logs do contêiner (sem expor segredos).
- Estrutura: paridade das árvores de skills, wrappers, render, `waves validate`.

## 3. Inventário do projeto

- 1.020 arquivos versionados: hub de ferramentas (BMAD, Waves, Impeccable), documentação e **uma
  aplicação**, `coolify-tg-relay/` (FastAPI, ~1.650 linhas em `app/`).
- 66 skills em `.agents/skills/` e em `.claude/skills/`; 66 wrappers em `.opencode/commands/`.
- Fora do git: `_bmad-output/samba-rede-local/` (10 documentos, `smb.conf.exemplo` e scripts de
  backup). Trata da rede local e o repositório é público: decidir antes de versionar (E6).

## 4. Aplicação `coolify-tg-relay`

### 4.1 O que está bom

- 81 testes passam; `ruff check` limpo.
- Segredo do webhook comparado com `hmac.compare_digest` e mínimo de 32 caracteres.
- Logs do `httpx` em `WARNING` para não gravar o token do bot; `--no-access-log` oculta o segredo
  da URL. Nenhuma URL com token do bot foi encontrada nos logs.
- Contêiner sem porta publicada, usuário não root, `no-new-privileges`, `healthcheck`.
- Bot exige usuário **e** chat autorizados; ações pedem confirmação com validade de 60 s.
- Locks sem vulnerabilidades conhecidas segundo a API JSON do PyPI.

### 4.2 Problemas

**R1 — Notificação presa após erro de rede (Alta, reproduzido).**
`TelegramClient` e `CoolifyClient` deixam `httpx.HTTPError` passar sem convertê-lo em
`TelegramError`/`CoolifyError`. O dispatcher só captura `TelegramError`, então a passada é abortada.
Os itens já reivindicados por `claim_due` ficam em `processing`, e `requeue_stale` só roda na
inicialização (e só para itens com mais de 5 minutos). Logs: falhas do dispatcher em 2026-11-13
(`ConnectError`) e 2026-12-09 (`ConnectError` e `ReadTimeout`). Hoje não há itens presos (326 de 326
`sent`). No bot, o mesmo defeito impede a mensagem "não foi possível consultar o Coolify" e descarta
o restante do lote de atualizações, porque o `offset` já avançou.

**R2 — Sem `.env` em disco (Alta).** O contêiner foi criado a partir de
`/home/hsantos/app/coolify-tg-relay`, diretório que não existe mais. Se o contêiner for removido,
os segredos precisam ser recriados.

**R3 — Polling curto e logs verbosos (Baixa).** `get_updates` não envia `timeout`, então o bot
consulta a cada 2 s, apesar de o log dizer "long polling". O log tem cerca de 93 mil linhas desde
2026-11-09, com 616 `ReadTimeout` e 353 `ConnectTimeout`, e o Compose não limita o tamanho.

**R4 — `compare_digest` com caractere não ASCII (Baixa, reproduzido).** Lança `TypeError`; um
`POST /hook/é` responderia 500 em vez de 401.

**R5 — Build não reprodutível (Baixa).** `ghcr.io/astral-sh/uv:latest` e `python:3.13-slim` sem
fixação de versão.

**R6 — Formatação (Baixa).** `ruff format --check` reformataria 8 arquivos.

## 5. Framework e configuração

| Verificação | Resultado |
|---|---|
| Paridade `.agents/skills` × `.claude/skills` | OK; diferenças só em `impeccable` (esperado) |
| Wrappers do OpenCode | OK, 66 de 66 |
| BMAD | 6.12.4, a última da linha 6.x |
| `waves validate` | Duas falhas esperadas: sem `sprint-status.yaml` e árvore suja (pasta não versionada). Aviso: módulo TEA ausente |
| Integridade do bundle do Waves | `SHA256SUMS` OK |
| RTK | Integrado aos dois agentes |
| MCP `rea` | **Falha** (`Cannot find module …/_npx/…/rea`), no Claude Code e no OpenCode |
| Hooks do Impeccable | **Ausentes**: não há `.claude/settings.local.json` nem `.impeccable/` |
| Regra "renderizar toda skill" | **Incorreta**: só 4 de 66 têm `workflow.md` (`bmad-build`, `bmad-build-auto`, `bmad-angular21`, `bmad-java21`); nas demais o script responde `HALT` |
| `AGENTS.md` → *Project State* | **Desatualizado**: afirma que não há código e não cita `coolify-tg-relay` |
| Caminho `/home/hsantos/app` | **Inexistente**, citado em `AGENTS.md`, `CLAUDE.md`, nos três READMEs e em outros documentos |
| `.claude/settings.json` | Allow-list ampla (`python:*`, `pip:*`, `uvx:*`, `git checkout/merge/rebase:*`): executa código sem perguntar |
| `tools-registry.md` | Defasado em uv, CrewAI, gh, RTK, npm, Claude Code, OpenCode, Superpowers e SO |

**Advisory `ghs_`** (`~/.config/dev-advisories/`): o relay não trata tokens do GitHub; sem impacto.

## 6. Host (o que afeta o projeto)

- Ubuntu **26.04.1** (o registro diz 24.04.4).
- `apt`: 2 pacotes de segurança pendentes (`libtirpc-common`, `libtirpc3t64`).
- `docker.list` e `cloudflared.list` desativados pela atualização do sistema; o Docker instalado é o
  pacote de `noble`.
- PPA `deadsnakes` ainda aponta para `noble`.
- Coolify 4.7.13 (atual) com Traefik 3.8.0; CLI `coolify` 1.8.0.

## 7. Versões — registrada × instalada × disponível

| Ferramenta | Registro (2026-11-10) | Instalada | Disponível | Classe | Plano |
|---|---|---|---|---|---|
| BMAD Method | 6.12.4 | 6.12.4 | 7.3.0 | major, bloqueada pelo Waves | D1 |
| Riaworks Waves | 3.6.12.4 | 3.6.12.4 | não verificável | — | D2 |
| Impeccable | 4.8.2 | 4.8.2 | 4.13.22 | minor | C6 |
| Superpowers | 7.0.0 / 7.0.2 | 7.0.2 | 7.1.0 | minor | C5 |
| REA (`rea-agents`) | 6.8.0 | quebrada | 7.2.0 | major | B2 |
| Claude Code | 2.1.319 | 2.1.358 | 2.1.358 | atual | — |
| OpenCode | 2.2.6 | 2.4.3 | 2.7.0 | minor | C4 |
| RTK | 1.2.0 | 1.2.1 | 1.4.0 | minor | C3 |
| uv | 0.13.7 | 0.13.9 | 0.14.0 | minor com *breaking* | C2 |
| CrewAI | 1.15.39 | 1.15.44 | 1.15.56 | patch | C7 |
| GitHub CLI | 2.103.3 | 2.105.0 | 2.108.0 | minor | C2 |
| Node.js (24 LTS) | 24.22.2 | 24.22.2 | 24.24.0 | segurança | C1 |
| Node.js (26 LTS) | — | — | 26.15.1 | major | D3 |
| npm | 12.2.2 | 12.2.3 | 12.2.3 | atual | — |
| corepack | — | 0.36.0 | 0.37.0 | minor | C1 |
| nvm | — | 0.40.7 | 0.42.0 | minor | C1 |
| Python (sistema / uv) | 3.14.4 | 3.14.4 / 3.14.10 | 3.15.3 (tag) | minor | D4 |
| Git | 2.53.0 | 2.53.0 | 2.98.0 | distro | D5 |
| ripgrep | 15.2.0 | 15.2.0 | 16.0.0 | major | D6 |
| tmux | 3.6 | 3.6a | 3.8b | distro | D5 |
| Docker Engine | — | 29.8.2 | 29.10.2 | minor | B3 |
| Coolify CLI | — | 1.8.0 | 1.12.0 | minor | C8 |
| Traefik (proxy do Coolify) | — | 3.8.0 | 3.8.3 | patch | C8 |
| Dependências do relay | — | lock de 2026-11-09 | FastAPI 0.170.9, Uvicorn 0.58.0, httpx 0.29.0 etc. | testadas: 81 passam | C9 |
| Angular (alvo da skill) | 21 | 21 | 22.3.4 (21 segue LTS) | conteúdo | D7 |
| Java (alvo da skill) | 21 | 21 | 25 LTS | conteúdo | D7 |

## 8. Limites desta auditoria

- **Waves upstream**: `riaworks/waves` responde 404 e não há pacote no PyPI; não sei se existe
  bundle mais novo.
- Nenhuma atualização foi aplicada. A correção de R1 e as dependências novas do relay foram testadas
  em cópia descartável (84 e 81 testes); a imagem Docker não foi reconstruída.
- Revisão de código manual e de passada única; `format.py` e `templates.py` não foram lidos.
- Vulnerabilidades consultadas só para o lock do relay e o CrewAI (PyPI). Sem `npm audit` nem
  varredura de CVE do sistema ou das imagens.
- `impeccable detect` não se aplica: não há interface web no repositório.
- Outros projetos e contêineres da máquina ficaram fora do escopo.

## 9. Adendo — commits da `main` remota (`d2d04aa..fb779f6`)

A auditoria leu a pasta local sem fazer `git fetch`. Os 3 commits (16 arquivos, 2.190 linhas)
acrescentam uma segunda aplicação (`app/`, `modules/`, `tests/`, `Dockerfile`, `pyproject.toml`,
`.env.example`), PRD, arquitetura, `DESIGN.md`, `EXPERIENCE.md`, análise do Coolify, o override
PT-BR em `_bmad/custom/config.toml` e uma `SKILL.md` do Impeccable alterada.

Verificado em cópia descartável de `fb779f6`:

| # | Achado | Severidade | Plano |
|---|--------|------------|-------|
| N1 | `app/onboarding.html:243` usa `${require(...)}` fora de template string: `SyntaxError`, o formulário inteiro não executa | **Alta** | B4 |
| N2 | Nenhuma rota serve o onboarding (`/onboarding` → 404) | Alta | B4 |
| N3 | Os 4 testes falham: o caminho usa `.parent.parent.parent` e sai do repositório. Corrigido o caminho, 2 ainda falham (pergunta 7 sem `options`; HTML sem `7/7` ou `step7`) | Alta | B4 |
| N4 | CORS com `allow_origins=["*"]` e `allow_credentials=True` devolve qualquer origem como permitida com credenciais. Sem autenticação hoje, vira falha real quando houver | Média | B5 |
| N5 | Health check em `/health`; a arquitetura define `/api/v1/health` (404) | Baixa | B5 |
| N6 | `SKILL.md` do Impeccable em `.claude/` aponta para scripts em `.opencode/` | Média | C6 |
| N7 | `impeccable detect`: 5 anti-padrões, entre eles contraste 1,1:1 e 3,8:1 | Média | B4 |
| N8 | Sem lockfile; `ruff check app tests` aponta 2 erros | Baixa | B5 |
| N9 | Arquitetura cita agentes removidos ou inexistentes (`python314`, `postgres18`, `docker`, `fastapi`, `tailwind`) | Baixa | E2 |

Não há épicos nem `sprint-status.yaml`. Não encontrei contêiner desta aplicação nesta máquina.
Correções ao texto acima: o repositório tem **duas** aplicações, e o *Project State* do `AGENTS.md`
("no application code") está errado também por causa desta.

Não revisado: conteúdo do PRD, de `DESIGN.md`, `EXPERIENCE.md` e da análise do Coolify; build da
imagem desta aplicação.

## 10. Verificação de pacotes e dependências (somente leitura)

Nada foi instalado nem atualizado.

- **Relay:** sem vulnerabilidades conhecidas na OSV para os 31 pacotes do lock. Há 3 patches, 1 minor
  e 3 trocas de `0.x` (FastAPI, Uvicorn, httpx), já testadas na seção 4 (81 testes passam).
- **Sistema e ferramentas:** 2 pacotes de segurança no `apt` (`libtirpc`), `corepack` 0.37.0 e
  CrewAI 1.15.56. Pacotes `pip` do usuário têm versões novas, mas não convém atualizar em lote.
- O restante da máquina está em um relatório privado, fora do git.

## 11. Atualizações aplicadas (2027-01-01, com autorização do usuário)

| Item | Antes → depois | Verificação | Voltar atrás |
|---|---|---|---|
| `libtirpc` (apt) | 0.1 → 0.1ubuntu0.1 | `apt` sem pendências | — |
| Node.js | 24.22.2 → 24.24.0 | `pnpm` 12.16.1 nos projetos | `nvm alias default 24.22.2` |
| npm / corepack / freebuff | 12.2.3 / 0.37.0 / 0.2.40 | `npm ls -g` | versões antigas seguem na 24.22.2 |
| nvm | 0.40.7 → 0.42.0 | shell limpo; perfil inalterado | reinstalar a tag anterior |
| REA | 6.8.0 (quebrado) → 7.2.0 global | conectado, 288 ferramentas | `npm rm -g rea-agents` |
| uv | 0.13.9 → 0.14.0 | 81 testes do relay | cópia em `~/.local/share/tool-backups/2027-01-01/` |
| GitHub CLI | 2.105.0 → 2.108.0 | checksum e `auth status` | idem |
| RTK | 1.2.1 → 1.4.0 | checksum e mesma saída do hook | idem |
| Coolify CLI | 1.8.0 → 1.12.0 | `coolify version` | idem |
| OpenCode | 2.4.3 → 2.7.0 | carrega o plugin Superpowers | idem |
| CrewAI | 1.15.44 (Python 3.14) → 1.15.56 (3.13) | `crewai version` | `uv tool install --force crewai==1.15.44` |

O arquivo `coolify-tg-relay/.env` foi recriado (`0600`, ignorado pelo git) e confere com o
contêiner. Os contêineres em execução não mudaram.

**Não aplicado:** Docker Engine e seu repositório apt, `cloudflared` do host (2026.10.0 → 2026.12.2),
Traefik, imagens de contêiner, pacotes `pip` do usuário, Impeccable (mudança no projeto),
dependências dos projetos, BMAD 7, Node 26, Python, Git e ripgrep 16.
