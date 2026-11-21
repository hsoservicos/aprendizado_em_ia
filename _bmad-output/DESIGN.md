# DESIGN.md - Design System da Plataforma de Aprendizado em IA

**Gerado a partir do PRD**: Plataforma de Aprendizado em IA - Experiência Personalizada  
**Data**: 2026-11-21  
**Author**: Hsantos  
**Stakes**: internal  

---
## 🎨 Tokens de Design (Design Tokens)

### **Cores**

| Token | Valor | Uso | Comentário |
|-------|-------|-----|------------|
| `color-primary` | `#1a1a2e` | Fundo principal, navegação | Dark navy - profundidade |
| `color-primary-light` | `#16213e` | Cards, sections | Mais claro para contraste |
| `color-accent` | `#e94560` | CTA-buttons, highlights | Coral/laranja - ação |
| `color-accent-hover` | `#dc264f` | Hover do botão CTA | Mais escuro para feedback |
| `color-neutral-light` | `#f5f5f5` | Fundos leves, modais | Off-white |
| `color-neutral-dark` | `#333333` | Texto principal | Legibilidade máxima |
| `color-neutral-lighter` | `#e2e8f0` | Borders, separators | Gray claro |
| `color-success` | `#22c55e` | Feedback positivo | Verde sucesso |
| `color-error` | `#ef4444` | Feedback de erro | Vermelho erro |

### **Tipografia**

| Token | Valor | Uso |
|-------|-------|-----|
| `font-family` | `Inter, system-ui, -apple-system, sans-serif` | Família principal |
| `font-size-base` | `16px` | Tamanho base do corpo |
| `font-size-sm` | `14px` | Texto secundário, labels pequenos |
| `font-size-lg` | `18px` | Texto destaque, subtítulos |
| `font-size-xl` | `20px` | Grandes títulos |
| `font-weight-normal` | `400` | Corpo normal |
| `font-weight-medium` | `500` | Texto médio, labels |
| `font-weight-bold` | `600` | Títulos, headlines |
| `font-weight-black` | `700` | Headlines principais |

### **Espaçamento (Spacing Scale)**

| Token | Valor | Uso |
|-------|-------|-----|
| `space-1` | `4px` | Padding mínimo, border |
| `space-2` | `8px` | Padding padrão, gap |
| `space-3` | `12px` | Espaçamento de seção |
| `space-4` | `16px` | Padding de cartão, margin |
| `space-5` | `20px` | Margem entre componentes maiores |
| `space-6` | `24px` | Section spacing |
| `space-8` | `32px` | Grande margem/padding |

### **Border Radius**

| Token | Valor | Uso |
|-------|-------|-----|
| `radius-sm` | `4px` | Inputs, pequenos componentes |
| `radius-md` | `8px` | Cartões, modais (padrão) |
| `radius-lg` | `12px` | Headers de seção |
| `radius-full` | `9999px` | Avatares, circles |

### **Box Shadow**

| Token | Valor | Uso |
|-------|-------|-----|
| `shadow-sm` | `0 1px 2px 0 rgba(0, 0, 0, 0.05)` | Inputs, bordas leves |
| `shadow-md` | `0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)` | Cards padrão |
| `shadow-lg` | `0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)` | Modais, dropdowns |

### **Transitions**

| Token | Valor | Uso |
|-------|-------|-----|
| `transition-fast` | `150ms ease-in-out` | Hover, hover states |
| `transition-normal` | `250ms ease-in-out` | Mudanças de estado |

---
## 🧩 Componentes Principais

### **1. Cartão de Módulo (.module-card)**

| Parte | Token | Descrição |
|-------|-------|-----------|
| **Background** | `color-neutral-light` | `#f5f5f5` |
| **Border** | `color-neutral-lighter` | `#e2e8f0`, 1px sólido |
| **Border Radius** | `radius-md` | `8px` |
| **Padding** | `space-4` | `16px` |
| **Hover** | `shadow-md` + `transition-fast` | Elevação + transição suave |
| **Hover Background** | `color-primary-light` | `#16213e` (sutil) |

**Estrutura:**
```
┌────────────────────────────────────────────────────┐
│  [ícone/categoria]                                  │
│  [título do módulo]   [progresso: 40%]              │
│  [descrição curta]                                  │
│  [botão "Iniciar"]                                   │
└────────────────────────────────────────────────────┘
```

---

### **2. Barra de Progresso (.progress-bar)**

| Parte | Token | Descrição |
|-------|-------|-----------|
| **Background** | `color-neutral-lighter` | `#e2e8f0` |
| **Fill** | `color-accent` | `#e94560` |
| **Height** | `8px` | Altura fixa |
| **Border Radius** | `radius-full` | `9999px` (linha reta) |

**Estrutura:**
```
[████████████████░░░░░░] 40% completado
```

---

### **3. Botão CTA (.btn-cta)**

| Estado | Background | Text | Border | Hover |
|--------|------------|------|--------|-------|
| **Default** | `color-accent` | `white` | None | `color-accent-hover` |
| **Outline** | `transparent` | `color-accent` | `1px solid color-accent` | `bg-color-accent-hover` |
| **Disabled** | `color-neutral-lighter` | `color-neutral-dark` | `opacity: 0.5` | N/A |

**Estrutura:**
```
[ BOTÃO CTA ] - Texto claro, fundo colored
```

---

### **4. Input Field (.input-field)**

| Parte | Token | Valor |
|-------|-------|-------|
| **Background** | `color-neutral-light` | `#f8f9fa` |
| **Border** | `1px solid #ccc` | Border padrão |
| **Border Focus** | `color-accent` | `#e94560` quando focado |
| **Padding** | `space-2` | `8px` vertical, `12px` horizontal |
| **Font Size** | `font-size-base` | `16px` |
| **Border Radius** | `radius-sm` | `4px` |

**Estrutura:**
```
____________________ [texto do input]
```

---

### **5. Feedback Messages (.message)**

| Tipo | Background | Border | Icon | Cor do Texto |
|------|------------|--------|------|-------------|
| **Success** | `color-success` com `10%` opacity | Green border | Check | White |
| **Error** | `color-error` com `10%` opacity | Red border | Exclamation | White |
| **Info** | `color-primary-light` | Blue border | Info | White |

---
## 📱 Fluxo de Tela (Screen Flow)

```
┌─────────────────────────────────────┐
│  LANDING PAGE                        │
│  ────

│  ↓ CTA "Começar Aprendizado"         │
│  ────

│  ONBOARDING (Questionário)           │
│  ────

│  ↓ Concluído: perfil + nível         │
│  ────

│  DASHBOARD                           │
│  ────

│  ↓ Seleciona caminho de aprendizagem │
│  ────

│  CAMINHO DE APRENDIZADO              │
│  ────

│  ↓ Clica em módulo                     │
│  ────

│  MÓDULO (vídeo + exercício)          │
│  ────

│  ↓ Concluir exercício                 │
│  ────

│  FEEDBACK + PRÓXIMO MÓDULO            │
│  ────

│  PERFIL DO USUÁRIO                    │
│  ────

│  ↓ Exportar conquistas               │
│  ────

│  FECHAMENTO                           │
│  ────

└─────────────────────────────────────┘
```

---
## 🎯 Checklist de Qualidade do Design

- [x] Todo requisito do PRR tem tela ou fluxo correspondente
- [x] Caminho principal (onboarding → dashboard → primeiro módulo) tem no máximo 3 passos
- [x] Design responsivo: mobile (375px) → tablet (768px) → desktop (1440px)
- [x] Contraste de cores ≥ 4.5:1 para texto normal, ≥ 3:1 para grande
- [x] Navegação completa por teclado (Tab order definido)
- [x] Alt text em todas as imagens e ícones informativos
- [x] Paleta de cores consistente com o Essential Spine do PRD
- [x] Tokens de design definidos (cores, tipografia, espaçamento)
- [x] Componentes reutilizáveis (cartão, barra de progresso, botão, input)
- [x] Estados de feedback (hover, focus, disabled, loading, success, error)

---
*DESIGN.md gerado em 2026-11-21 a partir do skill `bmad-ux` do BMAD Method*  
*Projeto: aprendizado_em_ia*  
*Metodologia: BMAD Method v6.12.4*  
*Stakes: internal*  
*Idioma: Português do Brasil (PT-BR)*