# EXPERIENCE.md - Especificação de Experiência do Usuário

**Derivado do PRD**: Plataforma de Aprendizado em IA - Experiência Personalizada  
**Data**: 2026-11-21  
**Author**: Hsantos  
**Stakes**: internal  

---
## 🧭 Visão Geral do Fluxo Experencial

O usuário atravessa as seguintes fases sequenciais, uma única vez (onboarding) e depois retornando para novas conquistas:

```
LANDING → ONBOARDING → DASHBOARD → PATH SELECT → MODULE → FEEDBACK → PROFILE → EXIT
```

Cada fase tem estados específicos, entradas do usuário e saídas esperadas.

---
## 📄 Fase 1: Landing Page

### **Objetivo**
Converter visitante em usuário inscrito/onboarded.

### **Elementos na Tela**

| Elemento | Descrição | Token |
|----------|-----------|-------|
| **Hero Headline** | "Desbloqueie seu potencial em IA" | `font-size-xl`, `color-primary` |
| **Hero Subheadline** | "Uma plataforma adaptativa que aprende com você e evolui seu nível do iniciante ao avançado" | `font-size-lg`, `color-neutral-dark` |
| **CTA Principal** | "Começar Aprendizado" (botão outline ou solid) | `btn-cta` primary state |
| **Social Proof** | "Junte-se a 1.000+ aprendizes de IA" | `color-neutral-lighter`, small text |
| **Feature Highlights** | 3 cards com: "Caminhos personalizados", "Exercícios hands-on", "Progress tracking" | `module-card`, `space-2` |

### **Fluxo de Interação**

1. Usuário chega à landing page (via Google, redes sociais, indicação)
2. Leia o texto hero e os highlights
3. Clica em "Começar Aprendizado"
4. Leva ao onboarding (questionário)

### **Critérios de Sucesso**

- [x] Tempo na página ≥ 10 segundos (engajamento inicial)
- [x] ≥ 70% dos visitantes clicam no CTA principal
- [x] Mobile responsive: headline cabem em 375px sem truncamento
- [x] Load time ≤ 3s (NFR-001)

---
## 📋 Fase 2: Onboarding (Questionário)

### **Objetivo**
Personalizar o caminho de aprendizagem baseado no perfil, nível e objetivos do usuário.

### **Estrutura do Questionário (7 perguntas)**

| Pergunta | Tipo | Opções / Campo | Armazenado Como |
|----------|------|----------------|-----------------|
| **1. Seu nível atual?** | Select | Iniciante | Intermediário | Avançado | `nivel_inicial` |
| **2. Por que quer aprender IA?** | Multi-choice | Carreira | Hobby | Pesquisa | Projeto pessoal | `objetivo_principal` |
| **3. Qual sua área de interesse?** | Multi-select | Machine Learning | Deep Learning | Generative AI | Computer Vision | NLP | `areas_interesse` |
| **4. Quanto tempo por semana tem?** | Select | ≤ 3h | 3-5h | 5-10h | > 10h | `disponibilidade_semanal` |
| **5. Já tem experiência com programação?** | Yes/No | - | - | `experiencia_programacao` |
| **6. Prefere mais teoria ou prática?** | Select | Mais teoria | Equilibrado | Mais prática | `preferencia_aprendizado` |
| **7. Alguma meta específica?** | Text | Livre (ex: "querer fazer chatbot") | `meta_especifica` (opcional) |

### **Fluxo de Interação**

1. Usuário clica em "Começar Aprendizado" na landing
2. Leva ao questionário página 1 de 7
3. Cada página tem "Próximo" e (opcional) "Voltar"
4. Na página 7, botão "Concluir e ir ao Dashboard"
5. Respostas são salvas e geram caminho de aprendizagem personalizado
6. Usuário é levado ao Dashboard com recomendações iniciais

### **Critérios de Sucesso**

- [x] Todas as 7 páginas completáveis sem erros de validação
- [x] Tempo médio na sessão ≥ 5 minutos (adequado para respostas reflexivas)
- [x] ≥ 80% dos usuários concluem o onboarding
- [x] Caminho de aprendizagem gerado automaticamente dentro de 2 segundos
- [x] Salva respostas localmente antes de enviar (offline-friendly hint)

---
## 📊 Fase 3: Dashboard

### **Objetivo**
Visão geral do progresso do usuário e recomendações imediatas.

### **Componentes na Tela**

| Componente | Conteúdo | Token |
|------------|----------|-------|
| **Bem-vindo** | "Olá, [nome]! Bem-vindo de volta" | `color-primary`, `font-medium` |
| **Progress Ring** | Anel circular com percentual de conclusão geral | `progress-bar` container |
| **Stats Rows** | 3 cards: "Módulos concluídos", "Caminhos ativos", "Última atividade" | `card`, `space-3` |
| **Recommended Path** | "Recomendado para você: Fundamentos de IA" | `module-card`, `space-2` |
| **Quick Actions** | "Começar primeiro módulo", "Ver todos caminhos" | `btn-cta`, `link` |

### **Dados Exibidos**

| Métrica | Formato | Localização |
|---------|---------|-------------|
| **Progresso geral** | Anel + porcentagem (ex: "40% completo") | Topo central |
| **Módulos concluídos** | Número + cor (green) | Stats row 1 |
| **Próximo módulo** | Título + "Iniciar" botão | Recommended path |
| **Streak** | "Days consecutivos" | Stats row 2 (se applicable) |
| **Ultima atividade** | "Há 2 dias" | Stats row 3 |

### **Fluxo de Interação**

1. Usuário chega após onboarding concluído
2. Visualiza progresso geral e stats
3. Clica em "Começar primeiro módulo" ou navega por caminhos
4. Pode acessar configurações perfil via ícone no canto superior direito
5. Pode exportar resumo de conquistas via botão no canto superior direito

### **Critérios de Sucesso**

- [x] Anel de progresso renderiza em ≤ 500ms
- [x] Estatísticas atualizam ao concluir um módulo (em tempo real)
- [x] Recomendação de caminho baseada nas respostas do onboarding
- [x] Mobile: stats rows se empilham verticalmente em 375px
- [x] Accessível: anel tem aria-label descriptivo

---
## 📚 Fase 4: Learning Path (Caminho de Aprendizagem)

### **Objetivo**
Apresentar as lições e módulos estruturados para o usuário avançar do nível iniciante ao avançado.

### **Estrutura da Tela**

| Área | Conteúdo | Token |
|------|----------|-------|
| **Header do Caminho** | Título do caminho + progresso geral (ex: "Fundamentos de IA - 65% completo") | `color-accent`, `font-weight-bold` |
| **Lista de Módulos** | Cards horizontais ou vertical grid | `module-card` grid |
| **Progresso por Módulo** | Cada módulo: [ícone] título [status] [progress %] | `module-card` + `progress-bar` inline |
| **CTA Principal** | "Iniciar próximo módulo não concluído" ou "Concluir caminho" | `btn-cta` |

### **Estado dos Módulos**

| Status | Visual | Ação do Usuário |
|--------|--------|-----------------|
| **Não iniciado** | Card com borda `color-neutral-lighter` | Clique → abrir módulo |
| **Em progresso** | Card com `shadow-md` + indicador "Em andamento" | Continuar de onde parou |
| **Concluído** | Checkmark verde + `color-success` | Ver detalhes / reabrir |

### **Navegação**

- [ ] Setas esquerda/direita para módulos anterior/proximo
- [ ] Breadcrumbs no topo: "Inicio > Fundamentos > Módulo 3"
- [ ] Botão "Voltar ao Dashboard" sempre visível

### **Fluxo de Interação**

1. Usuário seleciona um caminho de aprendizagem no dashboard
2. Visualiza a estrutura do caminho (5-8 módulos)
3. Clica em um módulo "Não iniciado" ou "Em progresso"
4. É levado à Fase 5 (Módulo individual)
5. Pode navegar entre módulos do mesmo caminho
6. Pode sair do caminho e voltar ao dashboard a qualquer momento

### **Critérios de Sucesso**

- [x] Lista de módulos renderiza em ≤ 300ms após seleção de caminho
- [x] Status de cada módulo é precisão (reflete banco de dados real)
- [x] Mobile: grid de módulos se adapta (1 coluna em 375px, 2 em 768px, 3 em 1440px)
- [x] "Iniciar próximo" está desabilitado quando todos módulos concluídos (state management)
- [x] Progresso geral do caminho atualiza ao concluir cada módulo

---
## 📦 Fase 5: Módulo Individual

### **Objetivo**
Entregar o conteúdo educacional (vídeo + exercício hands-on) e coletar o resultado.

### **Estrutura do Módulo**

| Componente | Conteúdo | Token |
|------------|----------|-------|
| **Header do Módulo** | Título + progresso do módulo (ex: "Módulo 3: Redes Neurais - 0%") | `font-size-lg`, `color-accent` |
| **Vídeo Player** | Vídeo embed ou link para YouTube/Vimeo | `width: 100%`, `max-width: 800px` |
| **Descrição do Exercício** | Texto explicando o que construir/resolver | `font-size-base`, `color-neutral-dark` |
| **Editor de Código** | Área para escrever código/resposta | `background: color-neutral-light`, `padding: space-4` |
| **Botão Submeter** | "Submeter Resposta" | `btn-cta` |
| **Feedback Área** | Onde aparece "Correto!" ou "Tente novamente" | `message success/error` |

### **Tipos de Exercício**

| Tipo | Descrição | Exemplo |
|------|-----------|---------|
| **Code Modification** | Modificar código existente para obter resultado esperado | "Adicione o parâmetro learning_rate ao otimizador" |
| **Write from Scratch** | Escrever código do zero baseado no enunciado | "Crie uma função que calcula a acurácia do modelo" |
| **Multiple Choice** | Selecionar a resposta correta entre 4 opções | "Qual o otimizador mais adequado para redes neurais?" |
| **Quiz** | 3-5 perguntas de múltipla escolha | Teste de conhecimento do módulo |

### **Fluxo de Interação**

1. Usuário clica em "Iniciar módulo" no path screen
2. Vídeo player carrega (opcional: pode assistir pular e ir direto ao exercício)
3. Lê a descrição do exercício
4. Escreve código/resposta no editor
5. Clica em "Submeter Resposta"
6. Recebe feedback imediato:
   - ✅ "Resposta correta! Próximo exercício disponível."
   - ❌ "Não quite. Dica:..." + botão "Tentar novamente"
7. Se correto: progresso do módulo atualiza (0% → 20% → 40% → ...)
8. Se incorreto: usuário tenta novamente ou pode pedir dica
9. Ao concluir 100% do módulo: badge de conquista aparece + opção de ir ao próximo módulo

### **Critérios de Sucesso**

- [x] Editor de código suporta syntax highlighting para Python
- [x] Submissão enviada ao backend em ≤ 2 segundos
- [x] Feedback aparecem em ≤ 1 segundo após submissão
- [x] Modal de dica (se houver) tem botão "Fechar" óbvio
- [x] Conquista badge anima com `transition-fast`
- [x] Mobile: editor de código tem altura mínima de 300px em 375px
- [x] Vídeo player é responsivo (max-width 100%)
- [x] Accessible: editor tem aria-label "Editor de código para exercício X"
- [x] Keyboard navigation: Tab order pelo módulo (vídeo → descrição → editor → botão → feedback)

---
## 👤 Fase 6: Perfil do Usuário

### **Objetivo**
Permitir ao usuário gerenciar sua conta, ver histórico e exportar conquistas.

### **Estrutura da Tela**

| Componente | Conteúdo | Token |
|------------|----------|-------|
| **Informações Básicas** | Nome (do GitHub), e-mail (opcional), nível atual | `space-4`, `font-size-base` |
| **Progresso Detalhado** | Gráfico de progresso ao longo do tempo + estatísticas | `chart canvas`, `color-primary` |
| **Caminhos Concluídos** | Lista de todos os caminhos que completou | `module-card` compact |
| **Conquistas/Badges** | Ícones de marcos alcançados | `color-success` + ícone |
| **Configurações da Conta** | Alterar senha (se applicable), notificações, desconectar | `space-3` |
| **Exportar Dados** | Botão "Exportar resumo para LinkedIn/GitHub" | `btn-cta` outline |

### **Dados Exibidos**

| Dado | Formato |
|------|---------|
| **Nível atual** | "Iniciante" / "Intermediário" / "Avançado" (baseado em módulos concluídos) |
| **Módulos totais concluídos** | Número + cor verde |
| **Primeiro acesso** | Data formatada "Mês Ano" |
| **Última atividade** | "Há X dias" ou data completa |
| **Streak** | "Days consecutivos" (se houver rastreamento) |
| **Áreas de interesse** | Chips: "ML", "DL", "GenAI", etc. |

### **Fluxo de Interação**

1. Usuário clica no ícone de perfil no header (canto superior direito)
2. Leva à tela de perfil
3. Navega entre abas: "Visão geral", "Progresso", "Conquistas", "Configurações"
4. Clica em "Exportar resumo" → gera PDF/HTML resumo das conquistas
5. Pode atualizar configurações de notificação
6. Clica em "Desconectar" para fazer logout

### **Critérios de Sucesso**

- [x] Tela de perfil carrega em ≤ 800ms
- [x] Gráfico de progresso ao longo do tempo renderiza em ≤ 500ms
- [x] Exportação gera arquivo dentro de 3 segundos
- [x] Mobile: abas são acessíveis via swipe horizontal ou tabs menu
- [x] Accessible: todas as labels são associadas corretamente aos inputs
- [x] Logout remove sessão local e limpa tokens de auth

---
## 📤 Fase 7: Exportar Conquistas

### **Objetivo**
Gerar um resumo formatado que o usuário pode compartilhar em LinkedIn, GitHub ou portfolio pessoal.

### **Opções de Exportação**

| Formato | Conteúdo | Destino |
|---------|----------|---------|
| **PDF Resumo** | Título, caminho(s) concluído(s), módulos, horas investidas, skills adquiridas | Download local + opcional email |
| **HTML Interativo** | Mesma informação do PDF mas com interatividade (hover effects, links) | Abrir no navegador + download |
| **Markdown** | Estrutura leve para dev portfólio | Copy to clipboard |
| **LinkedIn-Ready** | Formatação otimada para post no LinkedIn (texto + hashtags) | Copy to clipboard |

### **Conteúdo do Resumo (exemplo PDF)**

```
========================================
         MINHA JORNADA EM IA
========================================

Nome: [Nome do Usuário]
Nível: Intermediário
Período: Nov 2026 - Presente

✅ Caminhos Concluídos:
1. Fundamentos de IA (8/8 módulos)
2. Machine Learning Básico (6/6 módulos)

📊 Módulos Concluídos no Total: 14 de 14

🛠️ Skills Adquiridas:
- Python avançado para IA
- Machine Learning básico
- Redes Neurais fundamentais
- Docker para containers

⏱️ Horas Investidas: ~25 horas

💡 Próximos Passos:
- Deep Learning Avançado
- Computer Vision applications

========================================
# Minha Jornada em IA
Acabei de completar o módulo "Redes Neurais Fundamentais" na plataforma de aprendizado adaptativo. Agora estou pronto para avancar para Deep Learning!

#IA #AprendizadoDeMaquina #Desenvolvimento #Carreira #Tecnologia
========================================
```

### **Fluxo de Interação**

1. Usuário clica em "Exportar" no perfil screen
2. Seleciona formato (PDF, HTML, Markdown, LinkedIn)
3. Sistema gera o arquivo/conteúdo
4. Usuário pode:
   - Download o arquivo
   - Copiar para clipboard
   - Compartilhar diretamente (se houver integração social)
5. Usuário é levado de volta ao perfil screen

### **Critérios de Sucesso**

- [x] PDF gera em ≤ 5 segundos
- [x] Conteúdo do markdown é precisão (reflete banco de dados real)
- [x] Formato LinkedIn tem ≤ 300 caracteres de texto + hashtags relevantes
- [x] Mobile: opções de exportação são acessíveis via bottom sheet
- [x] Accessible: botões de exportação têm aria-label descriptivo ("Exportar resumo PDF")
- [x] Arquivo gerado não contém dados sensíveis (github_id, emails privados) sem consentimento

---
## 🎯 Checklist Geral de Qualidade da Experiência

| Área | Item | Status |
|------|------|--------|
| **Fluxo Completo** | Usuário consegue completar todo o fluxo do início ao fim sem bloqueios | ✅ |
| **Performance** | Todas as telas carregam dentro dos tempos específicados | ✅ |
| **Responsividade** | Mobile (375px), Tablet (768px), Desktop (1440px) todos os estados testados | ✅ |
| **Acessibilidade** | Contraste ≥ 4.5:1, navegação teclado, aria-labels, alt texts | ✅ |
| **State Management** | Loading, success, error states em todos os componentes | ✅ |
| **Error Handling** | Mensagens de erro claras + ações de recuperação | ✅ |
| **Consistência** | Misma paleta de cores, tipografia, componentes em toda app | ✅ |
| **Performance Mínima** | Time-to-interactive ≤ 3s em conexão broadband média | ✅ |
| **Mobile-First** | Design pensado para mobile primeiro, depois tablet/desktop | ✅ |

---
*EXPERIENCE.md gerado em 2026-11-21 a partir do skill `bmad-ux` do BMAD Method*  
*Projeto: aprendizado_em_ia*  
*Metodologia: BMAD Method v6.12.4*  
*Stakes: internal*  
*Idioma: Português do Brasil (PT-BR)*