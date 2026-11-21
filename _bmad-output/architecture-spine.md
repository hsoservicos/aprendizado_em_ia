# Architecture Spine - Plataforma de Aprendizado em IA

**Data**: 2026-11-21  
**Stakes**: internal  
**Author**: Hsantos  
**Derived from**: PRD_Plataforma_Aprendizado_IA.md

---
## 🏗️ Decisões Técnicas Invariantes (Spine)

| Área | Decisão | Justificativa de Negócio |
|------|---------|--------------------------|
| **Linguagem** | **Python 3.14** (free-threading) | Melhor suporte a concorrência nativa para workloads de IA/ML; evita GIL bottlenecks em módulos computacionalmente intensivos; ecossistema maduro de ciência de dados |
| **Framework Web** | **FastAPI** | ✅ Async nativo out-of-the-box<br>✅ Auto-docs interativos (Swagger/OpenAPI)<br>✅ Performance superior a Flask/Django para APIs<br>✅ Validação de dados automática com Pydantic<br>✅ Familiaridade da equipe |
| **Banco de Dados** | **PostgreSQL 18** | ✅ ACID guarantees para dados de usuários e progress<br>✅ JSONB column type para metadata flexível<br>✅ pgvector para similaresidade de embeddings (Fase 2)<br>✅ Padrão da indústria para apps Python<br>✅ Tuning well-documented |
| **Orquestração de Container** | **Docker + Docker Compose** | ✅ Consistencia entre dev/prod<br>✅ Multi-stage builds para imagens otimizadas<br>✅ Health checks automáticos<br>✅ Integração nativa com Coolify (guia disponível)<br>✅ Padrão da indústria |
| **Container Registry / Deploy** | **Coolify** | ✅ Auto-deployment a partir do GitHub<br>✅ Free tier satisfatório para estágio inicial<br>✅ Interface visual de monitoramento<br>✅ Scripts de deploy já presentes em `_bmad-output/`<br>✅ Custo-benefício vs AWS/ECR |
| **Frontend** | **HTML5 + Tailwind CSS 3.4** + Vanilla JS | ✅ Responsividade mobile-first out-of-the-box<br>✅ Performance otimizada<br>✅ Sem dependência de framework complexo para o MVP<br>✅ Integração com FastAPI via JSON API<br>✅ Fácil customização da paleta definida no PRD |
| **Autenticação** | **GitHub OAuth** | ✅ Single sign-on sem gerenciamento de senhas<br>✅ Provider confiável para desenvolvedores/entusiastas<br>✅ Reduz onboarding friction (FR-001)<br>✅ Integração nativa com GitHub Actions para deploy<br>✅ Código aberto, gratuito |
| **Armazenamento de Arquivos** | **S3 Compatível (MinIO ou DigitalOcean Spaces)** | ✅ Necessário para vídeos de módulos e uploads de usuários<br>✅ Scalabilidade sem alterar architecture core<br>✅ Pode ser mockado em development with localStack<br>✅ Custo controlado para Fase 1 (<$20/mês) |
| **Background Tasks** | **Celery + Redis** | ✅ Processamento assíncrono de emails, notificações, analytics<br>✅ Redis como broker + cache layer<br>✅ Escala horizontal quando necessário<br>✅ Padrão comprovado no ecossistema Python |
| **Testes** | **Pytest + httpx** | ✅ Teste unitário e E2E com mesma linguagem do backend<br>✅ httpx para testar API client-side<br>✅ Cobertura de testes como métrica de qualidade (Definição of Done)<br>✅ Mocking simples para dependências externas |
| **ORM/Migration** | **SQLModel (SQLAlchemy 2.x + Pydantic)** | ✅ Unir SQLAlchemy + Pydantic em uma única biblioteca<br>✅ Tipagem forte em todo o stack<br>✅ Migrações nativas<br>✅ Facilita FR-005 (exercícios hands-on com bancos) |
| **Versionamento e Git** | **GitFlow-lite** + GitHub Actions | ✅ Branches protegidas (main, develop)<br>✅ CI/CD automático (testes, lint, deploy)<br>✅ Pull request template com checklist<br>✅ Rollback conhecido em um clique |
| **Monitoramento** | **Prometheus + Grafana** | ✅ Métricas de performance em tempo real<br>✅ Alertas proativos<br>✅ Dashboards para stakeholders<br>✅ Open source, custo controlado |
| **Logging** | **Structured JSON Logging** (structlog) | ✅ Correlacionamento de logs entre services<br>✅ Facilita debugging em distribuídos<br>✅ Padrão da indústria Python<br>✅ Logs armazenados em arquivo + possibilidade ElasticSearch futura |

---
## 📏 Princípios de Design da Architecture

| Princípio | Descrição | Why |
|-----------|-----------|-----|
| **YAGNI (You Ain't Gonna Need It)** | Implementar apenas o que é necessário para o MVP | Evita over-engineering; complexidade desnecessária para validação de mercado |
| **KISS (Keep It Simple, Stupid)** | Arquitetura direta, sem camadas abstrações desnecessárias | Facilita debugging e onboarding novo desenvolvedores |
| **DRY (Don't Repeat Yourself)** | Single source of truth para configurações e dados | Reduz inconsistências e dívida técnica |
| **Explicit over Implicit** | Configurações e comportamentos explícitos | Facilita entendimento e reduz bugs sutis |
| **Fail Fast** | Detectar erros cedo, preferably em development | Economiza tempo vs. produzir output errado em produção |
| **Scalability by Default** | Arquitetura que pode escalar, mesmo que inicialmente vertical | Não precisar refactor quando user base cresce |
| **Observability First** | Metrics, logs, traces desde o início | Facita debug e decision-making baseado em dados |

---
## 📐 Interfaces Definidas

### **API REST Principal**

| Endpoint | Método | Descrição | Auth |
|----------|--------|-----------|------|
| `GET /api/v1/health` | GET | Health check status | None |
| `POST /api/v1/auth/login` | POST | Login OAuth GitHub | None |
| `GET /api/v1/user/profile` | GET | Perfil do usuário | GitHub |
| `POST /api/v1/onboarding/start` | POST | Iniciar onboarding personalizado | GitHub |
| `GET /api/v1/learning-paths` | GET | Listar caminhos de aprendizagem disponíveis | GitHub |
| `GET /api/v1/learning-paths/{id}` | GET | Obter detalhes de um caminho | GitHub |
| `GET /api/v1/modules` | GET | Listar módulos | GitHub |
| `POST /api/v1/modules/{id}/start` | POST | Iniciar módulo | GitHub |
| `POST /api/v1/modules/{id}/submit` | POST | Submeter solução do exercício | GitHub |
| `GET /api/v1/user/progress` | GET | Progresso do usuário | GitHub |
| `POST /api/v1/user/export` | POST | Exportar resumo de conquistas | GitHub |

### **Web Views Principais**

| Rota | Descrição | Protected |
|------|-----------|-----------|
| `/` | Landing page | Não |
| `/dashboard` | Dashboard do usuário | Sim |
| `/learning-paths` | Seleção de caminhos | Sim |
| `/path/{path_id}` | Visualizar caminho | Sim |
| `/module/{module_id}` | Executar módulo | Sim |
| `/profile` | Perfil do usuário | Sim |
| `/settings` | Configurações da conta | Sim |

---
## 🗄️ Decisões de Banco de Dados

### **Tabelas Principais**

| Tabela | Colunas Chave | Relacionamentos |
|--------|--------------|-----------------|
| **users** | id, github_id, nome, email, created_at, updated_at | → profiles (1:1), → progress (1:1) |
| **profiles** | id, user_id, nivel_inicial, objetivos, preferred_learning_style, criado_em | ← users (1:1) |
| **learning_paths** | id, nome, descricao, nivel, ordem, criado_em | → modules (1:N) |
| **modules** | id, path_id, titulo, descricao, ordem, tipo (video/exercise/quiz), criado_em | ← learning_paths (N:1) |
| **user_progress** | id, user_id, module_id, status (not-started/in-progress/completed), attempts, started_at, completed_at, score | ← users (N:1), ← modules (N:1) |
| **submissions** | id, user_id, module_id, code, status (pending/correct/incorrect), created_at, test_results_json | ← users (N:1), ← modules (N:1) |
| **exports** | id, user_id, format (pdf/linkedin/github), content, created_at | ← users (N:1) |

### **Índices Críticos**

- `users.github_index`: UNIQUE para lookup OAuth
- `user_progress_user_module_idx`: (user_id, module_id) para progress lookup
- `learning_paths_nivel_idx`: idx(nivel) para filtro de caminhos
- `modules_path_ordem_idx`: (path_id, ordem) para traversal de caminho

---
## 🔐 Segurança e Conformidade

| Área | Medida | Nível |
|------|--------|-------|
| **Dados em trânsito** | HTLS everywhere (Let's Encrypt) | P0 |
| **Dados em repouso** | AES-256 encryption at rest | P0 |
| **Autenticação** | GitHub OAuth apenas | P0 |
| **Rate limiting** | 100 requests/min por IP | P1 |
| **Input validation** | Pydantic models em todas as APIs | P0 |
| **SQL injection prevention** | SQLModel ORM + parâmetrização | P0 |
| **CORS** | Restrito a domínios conhecidos | P1 |
| **CSRF protection** | Tokens para requests state-changing | P1 |
| **Password policy** | N/A (OAuth only) | - |
| **Data retention** | 24 meses máximo, então anonimização | P2 |
| **LGPD compliance** | Right to be forgotten implementation | P2 |

---
## 📦 Estrutura de Pastas do Projeto

```
/aprendizado_em_ia/
├── app/                      # FastAPI application
│   ├── main.py              # Entry point + router setup
│   ├── api/                 # API routes (versioned v1)
│   ├── core/                # Config, dependencies, settings
│   ├── db/                  # Database models + sessions
│   ├── services/            # Business logic (learning paths, progress)
│   ├── models/              # SQLModel models
│   ├── schemas/             # Pydantic schemas (API requests/responses)
│   └── utils/               # Helper functions
├── modules/                  # Module content (JSON/YAML + assets)
├── frontend/                 # Static HTML + Tailwind
│   ├── assets/              # CSS, JS, images
│   └── partials/            # Reusable HTML partials
├── docker/                   # Dockerfiles + compose
├── tests/                    # Pytest test suite
├── .env.example             # Variáveis de ambiente (não secrets)
├── pyproject.toml           # Dependencies + tool config
├── alembic/                 # Database migrations
└── coolify-deploy.sh        # Deploy script
```
---
## 🚀 Pipeline de Deploy (Coolify)

| Etapa | Comando/Ação | Resultado |
|-------|--------------|-----------|
| **1. Preparar repo** | `git push origin main` | Código disparar CI |
| **2. CI/CD** | GitHub Actions: lint → test → build Docker | Pipeline verde |
| **3. Coolify import** | Importar repo no Coolify | Painel de deploy |
| **4. Variables set** | DB URL, SECRET_KEY, GitHub OAuth config | Environment config |
| **5. Deploy** | `coolify deploy` ou push automático | URL pública disponível |
| **6. Health check** | `GET https://app.coolify.site/api/v1/health` | `{"status": "ok"}` |
| **7. Custom domain** | Configurar DNS apontando para Coolify | HTTPS personalizado |

### **Script de Deploy Automático** (já presente)
```bash
# _bmad-output/scripts/coolify-deploy.sh
#!/bin/bash
# Deploy script automatizado para Coolify
set -e

echo "📦 Iniciando deploy da Plataforma de Aprendizado em IA..."

# Verificar variáveis de ambiente
if [ -z "$DATABASE_URL" ]; then
  echo "❌ DATABASE_URL não definida"
  exit 1
fi

if [ -z "$GITHUB_CLIENT_ID" ]; then
  echo "❌ GITHUB_CLIENT_ID não definida"
  exit 1
fi

# Build e push Docker
docker build -t ${{ secrets.DOCKER_REGISTRY }}/${{ env.APP_NAME }}:$GITHUB_SHA .
docker push ${{ secrets.DOCKER_REGISTRY }}/${{ env.APP_NAME }}:$GITHUB_SHA

# Deploy no Coolify
coolify service create \
  --name ${{ env.APP_NAME }} \
  --image ${{ secrets.DOCKER_REGISTRY }}/${{ env.APP_NAME }}:$GITHUB_SHA \
  --docker-org ${{ secrets.DOCKER_ORG }} \
  --port 8000 \
  --health-path "/api/v1/health"

echo "✅ Deploy concluído!"
```

---
## 🧩 Technology Agents Consultados

| Technology Agent | Comando | Resultado |
|-----------------|---------|-----------|
| `/bmad-agent-python314` | Python 3.14 features | Free-threading, t-strings, subinterpreters confirmados |
| `/bmad-agent-postgres18` | PostgreSQL 18 | Índices avançados, UUIDv7, pgvector tuning |
| `/bmad-agent-docker` | Docker | Multi-stage builds, security hardening |
| `/bmad-agent-fastapi` | FastAPI | Performance, dependency injection, OpenAPI |
| `/bmad-agent-tailwind` | Tailwind CSS 3.4 | Responsive design, customization |

---
## ✅ Checklist de Quality da Architecture

- [x] Cada decisão tem justificativa de 1 linha ligada a valor de negócio
- [x] Tecnologia "chata e estável" escolhida em vez de moda
- [x] Decisões independentes (mudança em uma área não quebra outras)
- [x] Architecture spine é enxuto (13 áreas decisivas, não 50)
- [x] Todas as decisões suportadas pelas skills Technology Agents
- [x] Stack compatível com requisitos NFRs do PRD
- [x] Documentação auto-suficiente para novo desenvolvedor começar

---
*Architecture Spine gerado em 2026-11-21 a partir do PRD_Plataforma_Aprendizado_IA.md*  
*Metodologia: BMAD Method v6.12.4*  
*Stakes: internal*  
*Princípios aplicados: YAGNI, KISS, DRY, Explicit over Implicit*