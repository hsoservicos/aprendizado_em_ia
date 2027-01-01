# Plano de Atualizações e Correções — 2027-01-01

> **Para agentes:** executar item a item (`superpowers:executing-plans`), marcando os checkboxes.
> Base: [`audit-report-2027-01-01.md`](audit-report-2027-01-01.md).
> **Estado:** em 2027-01-01 foram aplicados A1, B2, C1–C4, C7 e a CLI do C8 (seção 11 do relatório).
> O C5 foi executado sem mudança (a 7.1.0 ainda não está no marketplace; segue 7.0.2). Itens sem
> marca continuam pendentes, inclusive verificações. Cópias dos binários antigos:
> `~/.local/share/tool-backups/2027-01-01/`.

**Goal:** corrigir os defeitos achados na auditoria e levar as ferramentas às versões seguras.

**Architecture:** cinco fases em ordem de risco. Cada item é independente, com verificação e volta
atrás. Majors bloqueadas ficam registradas com o gatilho para reavaliar.

## Global Constraints

- Nunca rodar `sudo` sem apresentar o comando e obter aprovação explícita.
- BMAD fica `>= 6.12.4` e `< 7` enquanto o Waves for 3.6.12.x.
- Nunca atualizar com um run do `waves` em andamento.
- `rea-agents` 7.2.0 exige Node `^22.23.4 || ^24.22.1 || >=26.12.1`.
- Atualizar uma ferramenta por vez e registrar em `tools-registry.md`.
- O repositório é público: nada de segredos nem detalhes de segurança da máquina em commits.

## Review Focus

1. Recriar o contêiner do relay sem o `.env` → o serviço não sobe. Por isso A1 vem antes de B1 e C9.
2. Atualizar o Node troca o caminho absoluto gravado nas configs do MCP → C1 antes de B2, ou
   re-registrar o `rea` depois.
3. Atualizar o Impeccable sem re-espelhar `.agents/skills/` → os dois agentes divergem.
4. Atualizar o CrewAI mantendo Python 3.14 (o pacote declara `<3.14`) → combinação não suportada.
5. Erro de rede no relay não pode perder nem travar notificação → testes em B1.

**Ordem:** A (A2 primeiro) → C1 → B → C2–C9 → D → E.

---

## Fase A — Imediato

### A0. Segurança da máquina

- [ ] Seguir o anexo privado `~/auditoria-privada/2027-01-01-anexo-seguranca.md` (fora do git).

### A1. Recuperar o `.env` do relay

- [x] Executar na raiz do checkout principal:

```bash
cd /home/hsantos/aprendizado_em_ia/coolify-tg-relay
(umask 077; docker inspect coolify-tg-relay --format '{{range .Config.Env}}{{println .}}{{end}}' \
  | grep -E '^(TELEGRAM_[A-Z_]+|HOOK_SECRET|DATABASE_PATH|TZ|QUIET_HOURS|LOG_LEVEL|COOLIFY_[A-Z_]+)=' > .env)
cut -d= -f1 .env        # confere só os nomes
git check-ignore .env   # deve imprimir ".env"
```

- [x] Conferir que há `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `HOOK_SECRET`, `COOLIFY_API_TOKEN`.
- [ ] Guardar uma cópia no cofre de senhas.

### A2. Atualizar a pasta local

- [ ] `cd /home/hsantos/aprendizado_em_ia && git pull --ff-only` (3 commits; `samba-rede-local/` não
      conflita). Todos os itens abaixo partem da `main` atualizada.

---

## Fase B — Consertos

### B1. Relay: erro de rede não trava notificações

**Files:** Modify `coolify-tg-relay/app/telegram.py`, `app/coolify.py`, `app/worker.py`;
Test `coolify-tg-relay/tests/test_network_errors.py` (novo).

**Interfaces:** `TelegramClient` só lança `TelegramError`; `CoolifyClient` só lança `CoolifyError`.

- [ ] Escrever os testes:

```python
from datetime import UTC, datetime, timedelta

import httpx
import pytest

from app.coolify import CoolifyClient, CoolifyError
from app.store import Store
from app.telegram import TelegramClient, TelegramError
from app.templates import load_templates
from app.worker import Dispatcher

NOW = datetime(2026, 11, 9, 12, 0, tzinfo=UTC)


def _offline(request):
    raise httpx.ConnectError("offline", request=request)


def _http() -> httpx.AsyncClient:
    return httpx.AsyncClient(transport=httpx.MockTransport(_offline))


async def test_erro_de_rede_vira_telegram_error_sem_vazar_token():
    async with _http() as http:
        with pytest.raises(TelegramError) as erro:
            await TelegramClient("segredo", "1", http).send_message("oi")
    assert "segredo" not in str(erro.value)


async def test_erro_de_rede_vira_coolify_error():
    async with _http() as http:
        with pytest.raises(CoolifyError):
            await CoolifyClient("http://coolify:8080", "t", http).list_applications()


async def test_dispatcher_reagenda_quando_a_rede_falha(tmp_path):
    store = Store(str(tmp_path / "relay.db"))
    store.enqueue("k", {"event": "server_unreachable", "server_uuid": "s1"}, now=NOW)
    async with _http() as http:
        dispatcher = Dispatcher(store, TelegramClient("t", "1", http), load_templates())
        assert await dispatcher.dispatch_once(NOW) == 0
    assert len(store.claim_due(NOW + timedelta(minutes=1))) == 1
```

- [ ] `cd coolify-tg-relay && uv run pytest tests/test_network_errors.py -q` → 3 falhas.
- [ ] Em `telegram.py`, criar `async def _call(self, verb: str, method: str, **kwargs) -> httpx.Response`
      que capture `httpx.HTTPError` e lance `TelegramError(f"{method} falhou: {type(exc).__name__}")`.
      Usá-lo em `_post`, nos três envios de `send_message` e em `get_updates`. A mensagem leva só o
      tipo do erro, porque a URL contém o token.
- [ ] Em `coolify.py`, envolver a chamada de `_request` e lançar `CoolifyError`.
- [ ] `uv run pytest -q` → 84 passam; `uv run ruff check .` limpo.
- [ ] Defesa extra, com teste próprio: em `run_forever`, chamar `dispatcher.store.requeue_stale()`
      dentro do laço, para recuperar itens presos por qualquer outra exceção.
- [ ] Commit: `fix(relay): erro de rede reagenda a notificação em vez de travá-la`.
- [ ] Reimplantar (depois de A1):
      `docker compose -f coolify-tg-relay/compose.yml build --pull && docker compose -f coolify-tg-relay/compose.yml up -d`.
- [ ] Verificar: `docker inspect -f '{{.State.Health.Status}}' coolify-tg-relay` → `healthy`; enviar
      `/status` ao bot e um evento de teste pelo Coolify.

**Volta atrás:** antes do build, `docker tag coolify-tg-relay:local coolify-tg-relay:pre-2027-01`.
O volume `relay-data` é preservado porque o nome do projeto Compose vem do nome da pasta.

### B2. REA 7.2.0 (depois de C1)

- [x] `npx rea-agents@7.2.0 setup --client opencode --client claude_code --yes`
- [x] Conferir que o comando gravado em `~/.claude.json` e em `opencode.jsonc` aponta para um arquivo
      que existe. Se apontar para `~/.npm/_npx/…` de novo: `npm i -g rea-agents@7.2.0` e registrar
      `rea mcp`.
- [x] Reiniciar o agente; `claude mcp list` → `rea ✔`; `npx rea-agents@7.2.0 doctor --json`.
      (`healthy: true`; `environment_healthy: false` por não haver provider nativo.)
- [ ] Atualizar a seção REA do `AGENTS.md` e do registro. Providers nativos continuam opcionais.

**Volta atrás:** os arquivos `*.rea.backup` ao lado de cada config.

### B3. Docker: reativar o repositório (exige sudo, com aprovação)

- [ ] Gravar `/etc/apt/sources.list.d/docker.list` com o codinome `resolute`:
      `deb [arch=amd64 signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu resolute stable`
- [ ] `sudo apt update && apt-cache policy docker-ce` → candidato `29.10.x~ubuntu.26.04~resolute`.
      Se o `update` falhar para `resolute`, parar e reverter.
- [ ] Atualizar em janela de manutenção: o daemon reinicia e **todos** os contêineres caem por
      instantes (inclusive os do Coolify).
      `sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin`
- [ ] Verificar: `docker ps` com os contêineres `healthy`.
- [ ] Decidir sobre `cloudflared.list` (o túnel em uso é o contêiner) e o PPA `deadsnakes` (remover).

### B4. Onboarding funcionando

**Files:** `app/main.py`, `app/onboarding.html`, `tests/test_onboarding.py`.

- [ ] Trocar `.parent.parent.parent` por `.parent.parent` nos testes.
- [ ] Teste novo: `GET /onboarding` → 200 com `onboardingForm`; `GET /api/v1/onboarding/questions`
      → 200 com 7 perguntas. Rodar e ver falhar.
- [ ] Criar as duas rotas em `main.py`, lendo `modules/onboarding_questions.json`.
- [ ] No HTML, substituir `${require(...)}` por `fetch('/api/v1/onboarding/questions')`.
- [ ] Decidir o contrato dos 2 testes restantes: a pergunta 7 (`textarea`) não precisa de `options`;
      o teste de etapas deve verificar o comportamento, não o texto `7/7`.
- [ ] Corrigir o contraste apontado por `npx impeccable detect app/onboarding.html`.
- [ ] `uv run --extra dev pytest -q` verde; testar o formulário no navegador (celular e desktop).

### B5. Ajustes da API antes do primeiro deploy

- [ ] CORS: ler `CORS_ORIGINS_WHITELIST` do ambiente; sem `*` com credenciais.
- [ ] Expor `/api/v1/health` (manter `/health` para o `HEALTHCHECK`).
- [ ] Gerar e versionar `uv.lock`; `uv run --extra dev ruff check app tests --fix`.
- [ ] Servir o CSS gerado em vez do `cdn.tailwindcss.com`, indicado só para desenvolvimento.

---

## Fase C — Atualizações de baixo risco

### C1. Node 24.24.0, corepack e nvm

- [x] `nvm install 24.24.0 --reinstall-packages-from=24.22.2 && nvm alias default 24`
- [x] `npm i -g corepack@0.37.0`; nvm 0.42.0 pelo script oficial da tag.
- [x] Verificar: `node -v` → `v24.24.0`; `npm -v`; `npx bmad-method --version`.
- [x] Re-registrar o `rea` (B2), que grava o caminho do Node.

**Volta atrás:** `nvm alias default 24.22.2`.

### C2. uv 0.14.0 e gh 2.108.0

- [x] `uv self update 0.14.0`. Quebra relevante: cache endereçado por conteúdo; wheels com entradas
      duplicadas passam a ser rejeitadas.
- [x] Verificar: `uv tool list` e a suíte do relay.
- [x] gh: baixar `gh_2.108.0_linux_amd64.tar.gz` e `gh_2.108.0_checksums.txt`, conferir com
      `sha256sum -c --ignore-missing`, extrair em pasta nova e copiar `bin/gh` para `~/.local/bin/`.

**Volta atrás:** `uv self update 0.13.9`; guardar cópia do `gh` atual antes.

### C3. RTK 1.4.0

- [ ] `cp ~/.local/bin/rtk ~/.local/share/rtk/backups/rtk-1.2.1`
- [x] Baixar `rtk-x86_64-unknown-linux-musl.tar.gz` e `checksums.txt` de `rtk-ai/rtk` v1.4.0,
      conferir e instalar.
- [x] A 1.4.0 muda o `rtk init` (assistente guiado): **não** rodar de novo; só `rtk init --show`.
- [ ] Verificar: `git status` nos dois agentes sai condensado.

### C4. OpenCode 2.7.0

- [x] `opencode upgrade 2.7.0`
- [x] Atenção: a ferramenta `webfetch` foi removida (agora `fetch()` no Code Mode). Agentes próprios
      que negam `execute` precisam permitir. O projeto não define agentes próprios do OpenCode.
- [ ] Verificar: abrir no projeto, checar RTK, `/bmad-help` e o perfil `opencode-http` do Waves.

### C5. Superpowers 7.1.0

- [x] `claude plugin update superpowers@claude-plugins-official` (se o marketplace já tiver a 7.1.0).
- [x] `opencode plugin check` e depois `opencode plugin update` (sintaxe do OpenCode 2; o comando com
      `-f` que está no `AGENTS.md` ficou obsoleto).
- [ ] Remover o cache antigo 6.4.2 em `~/.cache/opencode/packages/` se continuar sem uso.
- [ ] Verificar com o teste de aceite do `AGENTS.md` ("Let's make a react todo list"). A 7.1.0 permite
      aprovar o design já na primeira resposta e pula o documento em correções pequenas.

### C6. Impeccable 4.13.22 e hooks

- [ ] Em branch separado: `npx impeccable@4.13.22 install -y --providers=claude,opencode --scope=project --force`
- [ ] Re-espelhar: `rm -rf .agents/skills/impeccable && cp -r .opencode/skills/impeccable .agents/skills/impeccable`
- [ ] Confirmar que `.claude/settings.local.json` passou a existir (hooks `SessionStart`,
      `PostToolUse`, `Stop`).
- [ ] `git status` para conferir que nenhuma skill customizada sumiu; reler as notas das releases
      entre 4.8.2 e 4.13.22 se o diff trouxer mudança de comandos, e ajustar o `AGENTS.md`.

### C7. CrewAI 1.15.56 em Python suportado

- [x] `uv tool install --force --python 3.13 crewai==1.15.56`
- [x] Verificar: `crewai version`. **Volta atrás:** `uv tool install --force --python 3.13 crewai==1.15.44`.

### C8. Coolify CLI e Traefik

- [x] `coolify update` → 1.12.0.
- [ ] Traefik 3.8.0 → 3.8.3 pela interface do Coolify (Servers → Proxy), em janela de manutenção.

### C9. Dependências e imagem do relay

- [ ] Depois de B1: `cd coolify-tg-relay && uv lock --upgrade && uv run pytest -q && uv run ruff check .`
- [ ] No `Dockerfile`, trocar `uv:latest` por `uv:0.14.0` e registrar o patch do `python:3.13-slim`.
- [ ] No `compose.yml`, adicionar `logging: {driver: json-file, options: {max-size: "10m", max-file: "3"}}`.
- [ ] Reimplantar como em B1.
- [ ] Anotar para depois: o Starlette avisa que `TestClient` com `httpx` está obsoleto (`httpx2`).

---

## Fase D — Majors e decisões (não aplicar agora)

| Item | Decisão recomendada | Reavaliar quando |
|---|---|---|
| D1. BMAD 7.x | **Manter 6.12.4.** O Waves exige `< 7`; a 7 troca `sprint-status.yaml` por árvore de tickets, renomeia `bmad-help`, deprecia `bmad-build`/`-auto` (7.3) e remove o `memlog.py` | Sair um Waves compatível, ou você decidir abandonar o Waves. Aí: backup de `_bmad/` e `_bmad-output/`, ensaio em clone |
| D2. Riaworks Waves | Manter; pedir ao fornecedor do bundle se há versão nova | Receber bundle novo |
| D3. Node 26 LTS | Manter 24 LTS | Todas as ferramentas validadas em cópia |
| D4. Python 3.15 | Manter 3.14 no sistema (é o da distro) | Distro oferecer |
| D5. Git 2.98 e tmux 3.8b | Manter os pacotes do Ubuntu; atendem os requisitos | Surgir necessidade concreta |
| D6. ripgrep 16 | Opcional; conferir antes se o RTK funciona com ela | Depois de C3 |
| D7. Skills Angular 21 / Java 21 | Angular 21 segue LTS. Criar skill para Java 25 LTS / Angular 22 só se houver projeto nelas | Primeiro projeto que exija |

---

## Fase E — Documentação e governança

- [ ] **E1. Caminho:** trocar `/home/hsantos/app` pelo caminho atual ou por `"$PWD"` em `AGENTS.md`,
      `CLAUDE.md`, nos três READMEs e nos guias ativos (não reescrever relatórios antigos).
      Verificar: `git grep '/home/hsantos/app' -- ':!*audit-report*' ':!*session-log*'` vazio.
- [ ] **E2. `AGENTS.md`:** corrigir *Project State* (existe `coolify-tg-relay`) e a regra de render
      (vale só para skills com `workflow.md`); atualizar as seções de hooks do Impeccable e do REA e o comando de atualização do plugin no
      OpenCode.
- [ ] **E3. Instaladores:** atualizar as versões fixadas em `install-linux.sh` e
      `install-windows.ps1` (BMAD 6.12.4 — **não** usar `@latest`, que hoje instala a 7), o nvm
      (v0.40.0) e validar com `test-local.sh`.
- [ ] **E4. Registro:** atualizar `tools-registry.md` e as tabelas dos READMEs após as fases B e C
      (inclusive Ubuntu 26.04 e Docker).
- [ ] **E5. Repositório:** proteger `main`; ativar Dependabot alerts; criar workflow de CI com
      `pytest`, `ruff check` e `ruff format --check` do relay; escolher uma `LICENSE`; revisar a
      allow-list do `.claude/settings.json` (`python:*`, `pip:*`, `uvx:*`).
- [x] **E6. `samba-rede-local/`:** decidido ignorar no git.
- [ ] **E7. Relay, melhorias menores:** long polling real (`timeout=25` em `getUpdates`, timeout HTTP
      de 35 s); comparar o segredo em bytes (evita o 500 com caractere não ASCII);
      `uv run ruff format .` em commit separado.

## Critério de conclusão

- [ ] `claude mcp list` sem falhas; `waves validate` só com a falha esperada de `sprint-status.yaml`.
- [ ] Suíte do relay verde, contêiner `healthy`, `.env` presente e ignorado pelo git.
- [ ] `apt list --upgradable` vazio para os pacotes deste plano.
- [ ] Registro atualizado com as versões finais.
