# Product Requirements Document: Plataforma de Aprendizado em IA - Experiência Personalizada

**Status**: draft  
**Created**: 2026-11-21  
**Updated**: 2026-11-21  
**Project**: aprendizado_em_ia  
**Author**: Hsantos  
**Communication Language**: Português do Brasil (PT-BR)  

---
## 📋 Essential Spine (Espinha Essential)

1. **Visão Geral**
   - Plataforma de aprendizado adaptativo em IA que personaliza conteúdo e ritmo baseado no perfil, objetivos e histórico de cada usuário

2. **Público-Alvo**
   - Desenvolvedores e entusiastas de IA do nível iniciante ao avançado
   - Foco em prática hands-on e aplicação real
   - Estudantes de ciência de dados e ML
   - Profissionais que querem atualizar skills em IA

3. **Problema/Oportunidade**
   - Aprendizado em IA é fragmentado: tutoriais isolados, currículos desatualizados, falta de prática guiada
   - Usuários não sabem por onde começar ou como avançar do nível iniciante ao avançado
   - Mercado carece de plataforma que adapte o conteúdo ao ritmo e perfil de cada usuário

4. **Objetivos de Sucesso**
   - ✅ Usuários concluírem pelo menos 3 módulos completos dentro da plataforma
   - ✅ Avaliação de nível inicial → avançada com acurácia ≥ 80%
   - ✅ Taxa de retenção ≥ 60% após 30 dias
   - ✅ Satisfação do usuário ≥ 4/5 em pesquisas pós-módulo
   - ✅ Compartilhamento de conquistas em redes sociais/profissionais

5. **Fora de Escopo (Non-Scope)**
   - Integração com plataformas de pagamento (será adicionado na Fase 2)
   - Aplicativo móvel nativo (versão responsiva web para Fase 1)
   - Certificações oficiais (parcerias futuras)
   - IA generativa para criação de conteúdo automatizada (Fase 2)

---
## 🎯 Metas e Métricas

| Métrica | Objetivo | Como Medir |
|---------|----------|------------|
| **Taxa de Conclusão de Módulo** | ≥ 70% | Contador de progresso por módulo |
| **Nível de Proficiência** | Inicial → Avançado | Avaliação antes/depois de cada módulo |
| **Retenção (30 dias)** | ≥ 60% | Tracking de usuários ativos mensais |
| **Satisfação (USP)** | ≥ 4/5 | Pesquisa pós-módulo (Google Forms / Typeform) |
| **Engajamento** | ≥ 3 sessões/semana | Contador de logins semanais |
| **CSAT (Customer Satisfaction)** | ≥ 80% | Pós-support interaction |

**Contra-métricas (cuidado para não otimizar estas):**
- Número de páginas vistas por sessão (pode indicar confusão, não engajamento)
- Tempo médio na plataforma (pode indicar getting stuck, não aprendizado)

---
## 👥 Personas

### persona: **Mariana, 28 anos, Developers Junior**
- **Contexto**: Recém-formada em Ciência da Computação, sente que suas skills em IA estão desatualizadas
- **Objetivo**: Conseguir um primeiro emprego como desenvolvedor de IA/ML
- **Dores**: Não sabe por onde começar, tutoriais são muito teóricos, não tem prática guiada
- **JTBD (Jobs To Be Done)**: Quer um caminho estruturado do zero ao prática, feedback imediato
- **Success Metrics**: Concluir 5 módulos, construir 3 projetos no portfólio, conseguir entrevista
- **Frustrações**: Cursos que prometem muito e entregam pouco, conteúdo desatualizado

### persona: **Carlos, 35 anos, Data Scientist Pleno**
- **Contexto**: Já tem experiência com ML tradicional, quer atualizar para Deep Learning/GenAI
- **Objetivo**: Migrar para técnicas modernas de IA e manter-se competitivo
- **Dores**: Conteúdo desatualizado, tutoriais não cobrem ferramentas atuais, mudança de ritmo
- **JTBD**: Quer bridge entre ML tradicional e IA generativa, prática com tools atuais
- **Success Metrics**: Concluir caminho de atualização, certificar-se em 2 frameworks, aplicar em projeto real
- **Frustrações**: Teoria sem prática, exemplos antigos, mudança muito rápida do campo

### persona: **Sofia, 22 anos, Estágiante em Data Science**
- **Contexto**: Estudante, precisa aprender IA para TCC e primeiros empregos
- **Objetivo**: Aprender o suficiente para concluir TCC e conseguir estágio
- **Dores**: Pouco tempo, orçamento limitado, precisa de caminho direto
- **JTBD**: Caminho rápido e eficiente, foco no essencial, custo baixo ou zero
- **Success Metrics**: Concluir módulo essencial para TCC, entender 3 frameworks chave
- **Frustrações**: Matemática muito avançada sem contexto, projetos que não funcionam

---
## ⚙️ Requisitos Funcionais (FRs)

| ID | Requisito | Prioridade | Descrição |
|----|-----------|------------|-----------|
| **FR-001** | Onboarding Personalizado | P0 | Ao criar conta, usuário responde questionário de nível e objetivos; plataforma sugere caminho personalizado |
| **FR-002** | Caminho de Aprendizado Adaptativo | P0 | Algoritmo que ajusta próxima lição baseada no desempenho, tempo gasto e objetivos declarados |
| **FR-003** | Biblioteca de Módulos | P0 | +20 módulos estruturados (Fundamentos → Avançado) com vídeos, leituras, exercícios hands-on |
| **FR-004** | Avaliação de Nível | P1 | Testes diagnóstico no início e fim de cada caminho para medir progresso |
| **FR-005** | Exercícios Hands-On | P0 | Código a ser escrito/ Modificações em notebooks IA/ ML com autograding |
| **FR-006** | Progress Tracking | P1 | Dashboard visual de progresso por caminho, módulos e lições |
| **FR-007** | Notificações Progressivas | P2 | E-mails/sistema mensagens quando usuário inativo > 3 dias |
| **FR-008** | Fórum da Comunidade | P3 | Espaço para perguntas, discussões, sharing de projetos |
| **FR-009** | Pesquisa de Satisfação | P2 | Popup curta pós-conclusão de módulo (1-3 perguntas) |
| **FR-010** | Exportar Portfólio | P1 | Gerar relatório/ resumo das habilidades conquistadas para LinkedIn/GitHub |

---
## 🌟 Requisitos Não-Funcionais (NFRs)

| ID | Requisito | Prioridade | Descrição |
|----|-----------|------------|-----------|
| **NFR-001** | Desempenho de Load Time | P1 | Páginas carregarem em ≤ 3 segundos (conexão broadband média) |
| **NFR-002** | Responsividade | P0 | Funcionar em mobile (375px), tablet (768px), desktop (1440px) |
| **NFR-003** | Disponibilidade | P1 | 99% uptime durante horário de uso (18h-22h BRT) |
| **NFR-004** | Segurança de Dados | P0 | Dados de usuário criptografados em repouso (AES-26) e trânsito (HTLS) |
| **NFR-005** | Scalabilidade | P2 | Suportar 1000 usuários simultâneos sem degradação significativa |
| **NFR-005** | Compatibilidade de Browser | P1 | Chrome ≥ 92, Firefox ≥ 90, Safari ≥ 14, Edge ≥ 92 |
| **NFR-007** | Acessibilidade Básica | P2 | Contraste ≥ 4.5:1, navegação por teclado, alt text em imagens |
| **NFR-008** | Mobile-First | P0 | Design prioritário para mobile, depois tablet/desktop |

---
## 📦 Escopo (In e Out)

### **In Scope (Dentro do projeto)**
- [x] Onboarding e questionário inicial
- [x] 5 caminhos de aprendizagem (Fundamentos, ML, DL, GenAI, Aplicações)
- [x] +30 módulos com vídeos, leituras, exercises
- [x] Avaliação diagnóstica inicial e final
- [x] Painel de progresso personalizado
- [x] Sistema de notificações
- [x] Fórum da comunidade (basics)
- [x] Exportar resumo de conquistas
- [x] Painel administrativo básico (usuários, progresso)
- [x] Integração com GitHub (login OAuth)
- [x] Responsividade mobile-first

### **Out of Scope (Fora do projeto - Fase 2)**
- [ ] Integração com payment provider (Stripe/PayPal)
- [ ] Aplicativo nativo iOS/Android
- [ ] Certificações oficiais
- [ ] IA generativa para criação de conteúdo
- [ ] Webinars ao vivo
- [ ] Marketplace de tutores particulares
- [ ] Analytics avançados (funil completo, A/B testing)
- [ ] Multi-idioma (PT-BR + EN apenas Fase 1)

---
## 🎨 Design & UX Guidelines

### **Essential Spine Visuais**
1. **Paleta de Cores**
   - Primary: `#1a1a2e` (dark navy - fundo)
   - Secondary: `#16213e` (mais claro)
   - Accent: `#e94560` (coral/laranja - CTA)
   - Neutral: `#f5f5f5` (fundo claro), `#333333` (texto)

2. **Tipografia**
   - Fonte principal: Inter (Google Font)
   - Títulos: peso 600/700
   - Corpo: peso 400/500
   - Tamanho base: 16px

3. **Componentes Principais**
   - **Cartão de Módulo**: border-radius 8px, shadow soft, hover transition 0.2s
   - **Progress Bar**: height 8px, background #e2e8f0, fill #e94560
   - **Botão CTA**: background #e94560, white text, hover #dc264f
   - **Feedback States**: loading (spinner), success (check), error (exclamation)

4. **Fluxo Principal**
   - Landing → Onboarding (questionário) → Dashboard → Caminho de Aprendizado → Módulo → Exercício → Avaliação → Próximo Módulo → Conquista → Perfil

### **Adapt-In Menu (conditional)**
- [x] **Compliance**: Dados criptografados, LGPD compliance notice
- [x] **Integração**: GitHub OAuth, webhook notifications
- [x] **Operacional**: Notificações, emails, feedback loops
- [x] **Monetização**: planos futuros (gratuito/pro), mas não na Fase 1
- [x] **Data Governance**: política de retenção, direito ao esquecimento

---
## 📊 Success Metrics (Métricas de Sucesso Definitivas)

| Meta | Indicador | Meta Numérica | Frequência |
|------|-----------|---------------|------------|
| **Engajamento** | Módulos concluídos por usuário | ≥ 3 em 30 dias | Por sessão |
| **Retenção** | Usuários ativos após 30 dias | ≥ 60% | Mensal |
| **Satisfação** | Nota CSAT | ≥ 4/5 | Pós-módulo |
| **Progresso** | Nível inicial → avançado | ≥ 80% precisão | Avaliação |
| **Aquisição** | Sign-ups / mês | ≥ 100 (Fase 1) | Mensal |
| **Churn** | Usuários que não retornam | ≤ 20% em 30 dias | Mensal |

---
## 📝 Addendum (Decisões Rejeitadas / Context)

| Decisão | Motivo | Status |
|---------|--------|--------|
| **Microserviços** da arquitetura | Prematuro para validação de mercado; complexity desnecessária Fase 1 | Rejeitada - simplificar para monólito Python/FastAPI |
| **IA generativa para conteúdo** | Qualidade imprevisível, risco de desinformação | Adiar para Fase 2 após validação de demanda |
| **Aplicativo nativo** | Custo elevado, manutenção dupla; PWA resolve 80% dos cases | Postergar; versão responsiva web primeiro |
| **Payment integration** | Mercado não validado; complicaria onboarding inicial | Fase 2 após validação de MVP |
| **Multi-idioma** | Recursos duplicados, manutenção maior; foco PT-BR primeiro | Fase 2 após estabelecer sucesso no mercado nacional |

---
## 📁 Artefatos Relacionados

| Arquivo | Propósito |
|---------|-----------|
| `addendum.md` | Decisões rejeitadas, contexto adicional, rationale |
| `.memlog.md` | Memória da sessão - todas as decisões, mudanças, overrides |
| `architecture-spine.md` | Decisões técnicas invariáveis (linguagem, banco, deploy) |
| `design-system.md` | Tokens de design, componentes, padrões UI |
| `epics-and-stories.md` | Épicos quebrados em stories rastreáveis |

---
## 🔄 Próximos Passos no Workflow BMAD

1. **Validar PRD** com stakeholders (usuários potenciais, equipe)
2. **Criar Architecture Spine** via `/bmad-architecture`
3. **Desenvolver DESIGN.md + EXPERIENCE.md** via `/bmad-ux`
4. **Quebrar em Épicos e Stories** via `/bmad-create-epics-and-stories`
5. **Sprint Planning** via `/bmad-sprint-planning`
6. **Build** story por story via `/bmad-build`
7. **Code Review** via `/bmad-code-review`
8. **Retrospective** do épico via `/bmad-retrospective`

---
*PRD gerado via skill `bmad-prd` em 2026-11-21*  
*Projeto: aprendizado_em_ia*  
*Metodologia: BMAD Method v6.12.4*  
*Idioma: Português do Brasil (PT-BR)*