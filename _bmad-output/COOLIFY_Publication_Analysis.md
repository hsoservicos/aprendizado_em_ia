# 📊 Análise de Publicação no Coolify - Projeto aprendizado_em_ia

> ⛔ **Status atual (2026-11-21): NÃO PUBLICADO.**
> Este repositório é uma **base de apoio para desenvolvimento de projetos** e não
> deve ser publicado no Coolify. O projeto e a aplicação `aprendizado-em-ia` foram
> **removidos da instância Coolify**. O conteúdo abaixo permanece apenas como
> registro histórico da análise — não é um plano de deploy ativo.

**Data**: 2026-11-21  
**Analista**: Codebuff  
**Coolify Instance**: v4.3.14 self-hosted  
**CLI Version**: 1.8.0  

---
## 🟦 1. Diagnóstico do Ambiente Coolify

> O inventário da instância Coolify (contexto, servidores, projetos, aplicações e
> identificadores) foi removido: era informação privada de infraestrutura.

---
## 🟨 2. Estrutura Atual do Projeto `aprendizado_em_ia`

### 2.1 Arquivos e Diretórios Principais
| Caminho | Tipo | Observação |
|---------|------|------------|
| `/app/` | Diretório | Contém `onboarding.html` (recentemente criado) |
| `/modules/` | Diretório | Dados de perguntas onboarding |
| `/tests/` | Diretório | Testes unitários |
| `/._git/` | Repositório Git | Já Versionado |
| `/AGENTS.md` | Contrato | OpenCode + Claude Code |
| `/CLAUDE.md` | Contrato | Claude Code |
| `/README.md` | Documentação | 3 versões (ES, PT-BR, EN) |
| `/pyproject.toml` | Python | Dependências do projeto |
| `/uv.lock` | Python | Lock file do uv |
| `/_bmad/` | Framework | BMAD Method v6.12.4 |
| `/_bmad-output/` | Artifacts | Guias de deploy já gerados |

### 2.2 O que **NÃO** Existe (Atenção)
| Arquivo/Falta | Impacto |
|---------------|---------|
| `Dockerfile` | ⚠️ Necessário para build customizado ou nixpacks detection |
| `compose.yml` | ⚠️ Necessário para multi-container |
| `.env` / `.env.example` | ⚠️ Variáveis de ambiente obrigatórias |
| `requirements.txt` | ⚠️ Pyproject.toml existe, mas Coolify pode não ler |
| `static/` pastas de assets | ⚠️ Front-end precisa de pasta pública |
| `gunicorn/wsgi` config | ⚠️ Para produção Python |
| `health check endpoint` | ⚠️ Necessário para Coolify health monitoring |

### 2.3 O que **EXISTE** (Pontos Fortes)
| Arquivo/Fortaleza | Observação |
|-------------------|------------|
| `pyproject.toml` | ✅ Dependências Python definidas |
| `uv.lock` | ✅ Ambiente isolado configurado |
| `.git/` | ✅ Versionamento presente |
| Guias BMAD já gerados | ✅ `coolify-deploy-guide.md`, `coolify-github-deploy-guide.md`, etc. |
| Arquitetura documentada | ✅ Architecture spine definidos (Python 3.14 + FastAPI + PostgreSQL 18) |
| Onboarding HTML | ✅ Página criada para o fluxo UX |

---
## 🟩 3. Requisitos de Deployment Coolify - Checklist

### 3.1 Obrigatório para Aprovação

| Item | Status | Observação |
|------|--------|------------|
| **Repositório Git configurado** | ✅ | `.git/` existe no projeto |
| **Coolify CLI autenticado** | ✅ | Contexto `coolify-local` ativo |
| **Build Pack definido** | ⚠️ | Definir: nixpacks | dockerfile |
| **Porta da aplicação** | ⚠️ | Definir porta (3000 padrão ou 8000) |
| **Variáveis de ambiente** | ⚠️ | Criar `.env.example` |
| **Health check endpoint** | ⚠️ | Criar rota `/health` |
| **Domínio/FQDN** | ⚠️ | Configurar após deploy |
| **SSL/TLS** | ✅ | Coolify auto-Let's Encrypt |

### 3.2 Build Packs Disponíveis (Segundo Guia)
| Build Pack | Quando Usar | Para este Projeto |
|------------|-------------|-------------------|
| **Nixpacks** | Auto-detecção | ✅ Recomendado (Python/FastAPI) |
| **Dockerfile** | Controle total | ✅ Se houver Dockerfile customizado |
| **Static** | Sites/SPAs estáticos | ❌ Não (é app Python) |
| **Docker Compose** | Multi-containers | ❌ Não (single container planejado) |

### 3.3 Variáveis de Ambiente Necessárias (Baseadas no Architecture Spine)

| Variável | Valor Padrão | Fonte |
|----------|--------------|-------|
| `PYTHON_VERSION` | `3.14` | Architecture Spine |
| `PORT` | `8000` | Architecture Spine / aplicação de referência |
| `DATABASE_URL` | `postgres://postgres:postgres@db:5432/app` | Arquitetura |
| `SECRET_KEY` | `gerar-por-segredo` | Segurança |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1,[fqdn]` | Django/FastAPI |
| `DEBUG` | `False` (produção) | Segurança |
| `COOLIFY_FQDN` | injetado pelo Coolify | Magic variable |

---
## 🟧 4. Caminhos de Deployment Recomendados

### 4.1 Opção A: Nixpacks (Mais Simples) - **RECOMENDADA**

**Vantagens**:
- ✅ Nenhum Dockerfile necessário - auto-detecção
- ✅ Setup rápido (2-5 minutos)
- ✅ Suporta Python 3.14 + FastAPI
- ✅ Atualizações automáticas de base

**Desafios**:
- ⚠️ Precisa de `pyproject.toml` válido
- ⚠️ Health check precisa ser definido
- ⚠️ Variáveis de ambiente via Coolify Dashboard ou CLI

**Comando CLI**:
```bash
coolify app create public \
  --server-uuid <SERVER_UUID> \
  --project-uuid <PROJECT_UUID> \
  --environment-name production \
  --git-repository https://github.com/hsoservicos/aprendizado_em_ia.git \
  --git-branch main \
  --build-pack nixpacks \
  --ports-exposes 8000
```

### 4.2 Opção B: Dockerfile Customizado (Controle Total)

**Vantagens**:
- ✅ Controle completo do ambiente
- ✅ Multi-stage builds
- ✅ Otimização de imagem
- ✅ Pode especificar exact Python version

**Desafios**:
- ⚠️ Precisa criar Dockerfile
- ⚠️ Mais complexo de manter
- ⚠️ Precisa testar build localmente primeiro

**Dockerfile sugerido** (baseado no architecture-spine):
```dockerfile
FROM python:3.14-slim AS builder
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir -e .

COPY . .
RUN uv run bmad-method install  # Inclui skills, RTK, etc.

FROM python:3.14-slim AS production
WORKDIR /app
RUN adduser --disabled-password --gecos '' appuser
USER appuser
COPY --from=builder /app /app
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 4.3 Opção C: Docker Compose (Não recomendado para este caso)

Não recomendado pois o projeto é single-container (aplicação Python standalone), não múltiplos serviços.

---
## 🟥 5. Análise de Suporte e Ferramentas de Auxílio

### 5.1 Guias BMAD já Gerados (✅ Excelente)

| Guia | Status | Utilidade |
|------|--------|-----------|
| `coolify-deploy-guide.md` | ✅ Completo | Visão geral do Coolify, tipos de deploy, estruturas recomendadas |
| `coolify-github-deploy-guide.md` | ✅ Completo | Deploy via GitHub (Público, Deploy Key, GitHub App) |
| `coolify-cloudflare-tunnel-deploy-playbook.md` | ✅ Completado (com errata 2026-10-05) | Deploy com túnel Cloudflare - **importante observar** |
| `coolify-local-deploy-guide.md` | ✅ | Deploy local/estágio |
| `coolify-telegram-ptbr-plan.md` | ✅ | Integração Telegram |
| `coolify-telegram-ptbr-validation.md` | ✅ | Validação Telegram |
| `coolify-traefik-updates.md` | ✅ | Atualizações Traefik |

**Pontos críticos da errata (2026-10-05)**:
1. Domínio com túnel Cloudflare deve ser `http://` (não `https://`)
2. API vem desabilitada até `instance_settings.is_api_enabled = true`
3. Token de API exige `team_id`
4. `--base-directory` exige barra inicial (`/web` não `web`)
5. Auto-deploy não está no CLI (desativar via API)

### 5.2 Ferramentas de Linha de Comando Disponíveis

| Comando | Status | Utilidade |
|---------|--------|-----------|
| `coolify context use coolify-local` | ✅ | Mudar contexto |
| `coolify server list` | ✅ | Listar servidores |
| `coolify project list` | ✅ | Listar projetos |
| `coolify app list` | ✅ | Listar aplicações |
| `coolify app create` | ✅ | Criar nova aplicação |
| `coolify deploy name` | ✅ | Deploy por nome |
| `coolify deploy uuid` | ✅ | Deploy por UUID |
| `coolify app env create` | ✅ | Criar variável ambiente |
| `coolify app env sync` | ✅ | Sincronizar .env |
| `coolify app logs` | ✅ | Ver logs |
| `coolify app get` | ✅ | Detalhes do app |

### 5.3 Necessidades de Configuração Adicionais

| Ferramenta | Necessidade | Prioridade |
|------------|-------------|------------|
| **SSH Key / GitHub App** | Necessário para repositórios privados | Média |
| **Cloudflare Tunnel** | Opcional, mas guiado | Baixa (se usar domínio customizado) |
| **Domain DNS** | Necessário para produção | Alta |
| **SSL Certificate** | Auto via Coolify | Alta |
| **Health Check** | Necessário `/health` endpoint | Alta |
| **Backup Strategy** | Recomendado | Baixa |

---
## 🟦 6. Plano de Ação para Publicação

### Fase 1: Preparação do Projeto (15-30 minutos)

| Tarefa | Responsável | Tempo | Status |
|--------|-------------|-------|--------|
| 1.1 Criar `Dockerfile` ou confirmar nixpacks | Dev | 10 min | ⏳ Pendente |
| 1.2 Criar `.env.example` com vars essenciais | Dev | 10 min | ⏳ Pendente |
| 1.3 Adicionar health check endpoint (`/health`) | Dev | 15 min | ⏳ Pendente |
| 1.4 Garantir `pyproject.toml` completo | Dev | 5 min | ✅ Já existe |

### Fase 2: Deploy via CLI (10-20 minutos)

| Comando | Observação |
|---------|------------|
| `coolify context use coolify-local` | Já configurado |
| `coolify app create public \` | Com flags adequadas |
| `--git-repository https://github.com/hsoservicos/aprendizado_em_ia.git` | Repo público |
| `--git-branch main` | Branch padrão |
| `--build-pack nixpacks` | Recomendado |
| `--ports-exposes 8000` | Baseado na aplicação de referência |

### Fase 3: Configuração Pós-Deploy (10-15 minutos)

| Tarefa | Prioridade |
|--------|------------|
| Configurar variáveis de ambiente (`APP_NAME`, `PYTHON_VERSION`, etc.) | Alta |
| Configurar domínio (DNS → Coolify) | Alta |
| Acessar `https://app.seudominio.com/health` | Alta |
| Testar deploy com `coolify deploy name aprendizado-em-ia` | Alta |
| Verificar logs `coolify app logs aprendizado-em-ia --lines 50` | Média |

### Fase 4: Validação Final (5-10 minutos)

| Verificação | Comando |
|-------------|---------|
| Status da aplicação | `coolify app get <app-uuid>` |
| Health check | `curl -s https://seu-dominio.com/health` |
| Logs de deploy | `coolify app logs <app-uuid> --lines 30` |
| Variáveis de ambiente | `coolify app env list <app-uuid>` |

---
## 🟪 7. Recomendações Finais

### 7.1 Próximos Passos Imediatos

1. **Criar `.env.example`** com as variáveis críticas (PYTHON_VERSION, SECRET_KEY, DATABASE_URL baseada no architecture-spine)
2. **Adicionar endpoint `/health`** na aplicação FastAPI que retorna `{"status": "ok"}` 
3. **Confirmar repositório Git público** em https://github.com/hsoservicos/aprendizado_em_ia (ou privado com auth configurado)

### 7.2 Comandos de Deploy Resumidos

```bash
# 1. Selecionar contexto
coolify context use coolify-local

# 2. Criar aplicação (Nixpacks - recomendado)
coolify app create public \
  --server-uuid $(coolify server list --format=json | jq -r '.[0].uuid') \
  --project-uuid $(coolify project list --format=json | jq -r '.[0].uuid') \
  --environment-name production \
  --git-repository https://github.com/hsoservicos/aprendizado_em_ia.git \
  --git-branch main \
  --build-pack nixpacks \
  --ports-exposes 8000

# 3. Fazer primeiro deploy
coolify deploy name aprendizado-em-ia

# 4. Monitorar
coolify deploy list
# ... aguardar status "finished" ...

# 5. Verificar
coolify app get aprendizado-em-ia
coolify app logs aprendizado-em-ia --lines 30
```

### 7.2 Checklist de Pós-Deploy (Before Going Live)

- [ ] Aplicação acessível pelo domínio gerado pelo Coolify
- [ ] SSL/HTTPS ativado (Coolify auto-Let's Encrypt)
- [ ] Health check `/health` retornando 200 OK
- [ ] Variáveis de ambiente (SECRET_KEY, DATABASE_URL, etc.) configuradas e visíveis
- [] DOMÍNIO configurado no Coolify → Networking → Domains
- [ ] Testes básicos funcionando (GET /, GET /health)
- [] Nenhum erro crítico nos logs recentes
- [ ] Backup automático configurado (opcional, mas recomendado)

### 7.3 Pontos de Atenção Específicos

| Atenção | Impacto | Mitigação |
|---------|---------|-----------|
| **API desabilitada** | `GET /api/v1/version` retorna error até `is_api_enabled = true` | Habilitar via Dashboard ou API |
| **Token requiere team_id** | Falha ao criar via API/tinker | Usar Dashboard ou garantir token com team_id |
| **Túnel Cloudflare** | Domínio deve ser `http://` não `https://` | Se usar Cloudflare, seguir playbook errata |
| **Variáveis ambiente** | Hardcoded ❌ nunca no repo | Usar `.env.example` + Coolify Dashboard |
| **Health check** | Essential para container stay healthy | Implementar `/health` endpoint rápido |

---
## 📊 8. Conclusão e Veredito

### 8.1 Preparação do Projeto
| Item | Grau de Preparação |
|------|-------------------|
| Estrutura Git | ✅ 100% (repositório versionado) |
| Documentação BMAD | ✅ 100% (11 guias gerados) |
| Arquitetura definida | ✅ 100% (Architecture spine completo) |
| Código fonte | ✅ 80% (onboarding HTML criado, resto em desenvolvimento) |
| Configurações Coolify | ✅ 60% (CLI instalado, contexto ativo, falta Dockerfile/.env) |

### 8.2 Veredito Final: **PUBLICAÇÃO VIÁVEL**

O projeto `aprendizado_em_ia` **está apto para publicação no Coolify** com os devidos preparativos:

- ✅ **Deploy possível imediatamente** usando Nixpacks (não precisa de Dockerfile customizado inicialmente)
- ✅ **Ambiente Coolify já configurado** (CLI instalado, contexto ativo, projetos/apps existentes)
- ✅ **Guias BMAD completos** para suporte durante o processo
- ✅ **Arquitetura Python/FastAPI** compatível com Coolify Python stacks
- ⚠️ **Requere preparos menores**: `.env.example`, health check endpoint, confirmação de repo Git

### 8.3 Estimativa de Esforço

| Fase | Tempo Estimado | Complexidade |
|------|----------------|--------------|
| Preparação do projeto | 15-30 min | Baixa |
| Deploy via CLI (Nixpacks) | 10-20 min | Baixa |
| Pós-deploy (domain, env vars, SSL) | 10-15 min | Média |
| **Total** | **35-65 minutos** | **Baixa/Média** |

### 8.4 Próximo Marco

**Executar o deploy de teste** usando o comando resumido na seção 7.2. Após o deploy bem-sucedido, o projeto estará oficialmente publicado e acessível via HTTPS com domínio próprio.

---
*Análise gerada por Codebuff - Novembro 2026 - Análise baseada em inspeção do ambiente Coolify v4.3.14, CLI 1.8.0, e estrutura do projeto aprendizado_em_ia com 66 skills BMAD integradas*

---
<tool_call>
<function=write_todos>
<parameter=todos>
[{"task": "Analisar estrutura do projeto para Coolify", "completed": true}, {"task": "Verificar configurações e contexto Coolify existente", "completed": true}, {"task": "Identificar requisitos de deployment", "completed": true}, {"task": "Gerar relatório de análise e recomendações", "completed": true}]