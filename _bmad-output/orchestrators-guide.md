# Guia de orquestradores — BMad, Waves, CrewAI e demais

**Auditoria de 2027-01-01.** Serve à manutenção desta base e a projetos novos e legados.
Cada afirmação diz de onde vem: **verificado** (executado nesta auditoria), **declarado**
(documentação do fornecedor) ou **não testado**.

## 1. Qual usar

| Situação | Use | Não use |
|----------|-----|---------|
| Uma história por vez, acompanhando | `/bmad-build` | — |
| Muitas histórias, sem acompanhar | Waves: `/waves-master-tui` | CrewAI |
| Várias histórias de um épico ao mesmo tempo | Waves: `/waves-master-parallelism <épico>` | dois loops nas mesmas histórias |
| Discutir uma decisão com várias visões | `/bmad-party-mode` (conversa, não executa) | — |
| Investigar dois ou mais problemas independentes | `dispatching-parallel-agents` (Superpowers) | — |
| O **produto** tem agentes de IA | CrewAI | Waves |

O questionário (`/bmad-project-profile`, perguntas `C01`–`C03`) faz essa escolha e grava
no perfil do projeto, com os avisos que se aplicam.

Regra única: **um loop autônomo por conjunto de histórias**. Waves, `bmad-build-auto` e
`subagent-driven-development` não trabalham juntos nas mesmas histórias.

## 2. Paridade entre os agentes

| Operação | Claude Code | OpenCode 2.7.0 | FreeBuff 0.2.40 |
|----------|-------------|----------------|-----------------|
| Skills BMad disponíveis | verificado | declarado (`.agents/skills/`) | verificado no binário que lê as árvores; execução não testada |
| `/bmad-build` acompanhado | em uso | não testado nesta auditoria | não testado |
| `waves validate` e `waves run --dry-run` | verificado | `validate` aprova, mas o run **não funciona** | sem adaptador |
| `waves run` real (com modelo) | não executado nesta auditoria | **não funciona** | sem adaptador |
| Paralelismo por épico | não testado | não testado | sem integração |
| RTK, hooks, Superpowers | configurados | RTK e Superpowers configurados; hooks do Waves não se aplicam | nenhum |

### Waves não funciona com o OpenCode 2.x

**Verificado:** o adaptador `opencode-http` do Waves 3.6.12.4 usa a API do OpenCode 1.x
(foi fixado contra a 1.18.2). Num servidor OpenCode 2.7.0, `POST /session` responde 405 e
`/global/health` devolve a página web; o adaptador exige uma resposta JSON e não considera
o servidor pronto. **`waves validate` não detecta isso**: aprova o perfil.

Saídas possíveis, nenhuma aplicada:

1. Rodar o loop sem supervisão no Claude Code (recomendado).
2. Usar OpenCode 1.18 ou 1.19 só para o loop (exige manter duas instalações; não testado).
3. Esperar o suporte à versão 2 no `bmad-loop`, projeto de origem do Waves: existe só no
   ramo `main`, ainda não lançado (a versão publicada, 0.13.2, não tem), com faixa
   verificada por eles de 2.0.21 a 2.0.27.

## 3. BMad Method

**Instalado:** 6.12.4. **Publicado:** 7.3.0 (2026-12-23).

### Por que permanecer na 6.12.4

- O Waves exige um projeto BMad v6 (piso 6.12.4).
- A v7 troca `epics.md` e `sprint-status.yaml` por uma árvore de *tickets*
  (`tickets.toml`), aposenta `bmad-prd`, `bmad-architecture`, `bmad-ux` e
  `bmad-sprint-planning`, e marca `bmad-build` e `bmad-build-auto` como obsoletos
  (ainda funcionam pelo nome; o substituto é `bmad-agent-dev`).
- As 7 skills técnicas próprias desta base renderizam com `_bmad/scripts/render_skill.py`;
  na v7 esse script fica dentro da skill `bmad`. **Precisariam de adaptação** (não testado).

Instale sempre com a versão fixada: `npx bmad-method@6.12.4 install`. Sem a versão, o
comando instala a v7.

### Quando migrar

Reavalie quando: o orquestrador escolhido suportar a v7 fora de modo experimental (o
`bmad-loop` a suporta como experimental), as skills próprias estiverem adaptadas e não
houver épico em andamento. A migração tem guia oficial e cópia de segurança, mas a guia não
descreve um procedimento de volta: faça `git commit` antes.
<https://docs.bmad-method.org/start/upgrade-from-v6/>

## 4. Riaworks Waves 3.6.12.4

Loop determinístico: escolhe a história, abre uma sessão nova para desenvolver, outra para
revisar, roda a verificação e faz o commit. Também planeja um épico em ondas paralelas.

### Antes de usar

- ⚠️ **As sessões rodam com `--permission-mode bypassPermissions`** (verificado no
  `--dry-run`): executam comandos sem pedir aprovação. Regras de aprovação escritas em
  `AGENTS.md` são instrução, não barreira. Use ambiente isolado, sem segredos e sem
  `sudo` ao alcance.
- `[verify] commands` vem **vazio** em `.waves/loop/policy.toml`: sem preenchê-lo, nada
  compila nem testa por conta do orquestrador. Exemplo Lazarus:
  `commands = ["lazbuild projeto.lpi"]`, mais o comando dos testes.
- `[scm] isolation` vem `"none"`: o trabalho acontece no branch atual. Crie um branch
  antes, ou use `"worktree"`.
- A origem citada (`github.com/riaworks/waves`) **responde 404**. A única fonte é o pacote
  em `_bmad-output/vendor/`: preserve-o; atualizações dependem de receber um novo pacote.

### Projeto novo (verificado até o `--dry-run`, numa pasta temporária)

```bash
git init
npx bmad-method@6.12.4 install --modules bmm --tools claude-code --yes
waves init --project . --cli claude
# planejar: /bmad-prd, /bmad-architecture, /bmad-create-epics-and-stories, /bmad-sprint-planning
git add -A && git commit -m "planejamento"   # o run exige árvore limpa
waves validate
waves run --dry-run                          # mostra histórias e comandos, sem executar
```

Antes do primeiro run real: abra `claude` uma vez no projeto e aceite a confiança da pasta
e os hooks. O loop pega histórias `backlog` e `ready-for-dev`. O aviso sobre o módulo TEA
ausente é esperado (módulo opcional).

### Projeto legado

1. `/bmad-project-profile` e `/bmad-project-context`.
2. Confirme que compila; registre o comportamento atual em testes antes de mudar.
3. `/bmad-code-review` como linha de base.
4. Histórias pequenas com `/bmad-create-epics-and-stories` e `/bmad-sprint-planning`.
5. `/waves-tests`, preencha `[verify] commands`, `waves validate`, `waves run --dry-run`.
6. Comece com uma história: `waves run --story <chave>`.

Manuais: `_bmad-output/vendor/riaworks-waves-3.6.12.4-linux/manuais/`.

### Alternativa: bmad-loop

`bmad-code-org/bmad-loop` 0.13.2 é o projeto de origem (declarado como beta experimental).
Aceita BMad v6 e, em modo experimental, v7; a versão publicada dirige OpenCode 1.x. Não
encontrei nele, pelo README, o equivalente ao paralelismo por épico do Waves. **Não foi
instalado nem testado.**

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
| `bmad-build-auto` | Claude Code, OpenCode | uma iteração sem supervisão; é o que o Waves executa |
| Subagentes do Superpowers | Claude Code (7.0.2), OpenCode (7.1.0) | execução de planos e investigações paralelas |
| Subagentes e tarefas em segundo plano | Claude Code | nativo; respeita o modo de permissão da sessão |
| FreeBuff | próprio | agente secundário; ver `tools-registry.md` §3.8 (dados) |

## 7. Fontes

Consulta em 2027-01-01.

- BMad: <https://github.com/bmad-code-org/BMAD-METHOD/releases> ·
  <https://docs.bmad-method.org/start/upgrade-from-v6/>
- bmad-loop: <https://github.com/bmad-code-org/bmad-loop>
- CrewAI: <https://pypi.org/project/crewai/> · <https://docs.crewai.com>
- Waves: pacote vendorizado (`_bmad-output/vendor/`), código instalado e execução local
