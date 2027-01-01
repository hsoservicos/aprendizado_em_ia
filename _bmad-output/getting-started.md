# Primeiros Passos

Este guia leva você do zero até a primeira tarefa, num **projeto novo** ou num **projeto que
já existe** (legado). Serve para desenvolvedores e para quem não programa todo dia e precisa
de ajuda com um projeto: os agentes fazem perguntas, explicam e propõem antes de mudar.

**Versão**: 2.0.0 · **Atualizado em**: 2027-01-01

---

## 1. Escolha o agente

O agente é o programa que conversa com você e trabalha nos arquivos. Os dois principais não
usam a mesma versão do BMad:

| | Claude Code (principal) | OpenCode |
|---|---|---|
| BMad | 7.3.0 (`.claude/skills/`) | 6.12.4 (`.agents/skills/`) |
| Primeiro comando | `/bmad` | `/bmad-help` |
| Loop sem supervisão | `bmad-loop` (experimental) | não há |

Os dois são serviços de IA: precisam de conta ou chave, e o que você mostra a eles é enviado ao
provedor do modelo. Não abra pastas com senhas ou dados de clientes sem autorização.

## 2. Instale o necessário

| Ferramenta | Para quê | Conferir |
|------------|----------|----------|
| Git | baixar a base e versionar o projeto | `git --version` |
| Python 3.12 ou mais novo | questionário e adoção | `python3 --version` |
| [uv](https://docs.astral.sh/uv/) | preparar as skills antes de usá-las | `uv --version` |
| Claude Code **ou** OpenCode | o agente | `claude --version` / `opencode --version` |

No Windows, use `python` onde o guia escreve `python3`.

Opcionais, instale quando precisar:

| Ferramenta | Para quê |
|------------|----------|
| [RTK](https://github.com/rtk-ai/rtk) | resume a saída do terminal para gastar menos. O Claude Code desta base o chama antes de cada comando; sem ele aparece um aviso (instale ou apague o bloco `hooks` de `.claude/settings.json`) |
| Node.js 20.12+ | Impeccable (revisão de telas) e atualização do BMad |
| GitHub CLI (`gh`), ripgrep (`rg`) | GitHub e busca rápida |
| tmux 3.2+ | só para o `bmad-loop` |

Há instaladores para a máquina toda em `_bmad-output/scripts/` (`install-linux.sh` e
`install-windows.ps1`). Leia o script antes de executar: ele instala programas no sistema.

## 3. Leve a base para o seu projeto

Baixe a base **uma vez**, numa pasta só dela:

```bash
git clone https://github.com/hsoservicos/aprendizado_em_ia.git
```

Depois copie o que interessa para o seu projeto. Vale para os dois casos:

```bash
# projeto novo: crie a pasta antes
mkdir meu-projeto && git -C meu-projeto init

# projeto existente: faça um commit (ou uma cópia de segurança) e crie um branch
git -C /caminho/do/projeto checkout -b adotar-base

# primeiro só veja o que seria copiado, depois copie
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto --simular
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto --usuario "Seu Nome"
```

O script:

- copia as skills, o questionário, os diagnósticos e as instruções dos agentes;
- **nunca sobrescreve** um arquivo seu: lista o que manteve para você comparar;
- acrescenta ao `.gitignore` os arquivos locais desta máquina;
- **não** leva a lista de comandos pré-aprovados do Claude Code (`--com-permissoes` leva;
  leia antes a lista em `.claude/settings.json` da base);
- leva as licenças do que copiou para `licencas-da-base/`, sem criar `LICENSE` no seu projeto;
- não copia as aplicações nem a documentação da própria base;
- recusa um projeto que **já usa o BMad** (`_bmad/`), para não misturar as instalações.

Se o seu projeto já tem `CLAUDE.md`, acrescente nele uma linha com `@AGENTS.md`.

## 4. Responda o questionário

O perfil (`docs/perfil-do-projeto.md`) diz aos agentes o que é o projeto, em que tecnologia,
com quais cuidados e **quais especialistas usar**. Dentro da pasta do seu projeto:

```bash
# sem IA, no terminal
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial   # só o indispensável
python3 _bmad-output/scripts/project-init-questionnaire.py --atualizar   # completar depois
python3 _bmad-output/scripts/project-init-questionnaire.py --especialistas
python3 _bmad-output/scripts/project-init-questionnaire.py --validar     # pronto para começar?
```

No fim, responda `s` em *As respostas estão corretas?*: só `Enter` deixa o perfil pendente.

Ou, dentro do agente, `/bmad-project-profile`: ele examina o código e pergunta uma coisa de
cada vez. Nas perguntas, `?` explica e o que você não souber fica `pendente`. Não registre
senha, token nem dado pessoal.

## 5. Abra o agente

```bash
claude      # ou: opencode
```

Peça em português, com suas palavras. O primeiro comando mostra onde você está e o próximo
passo: `/bmad` no Claude Code, `/bmad-help` no OpenCode. Na primeira vez, o Claude Code pede
para confiar na pasta: confira o conteúdo antes de aceitar.

> No Claude Code, o `/bmad setup` só é necessário para mudar respostas. Se ele oferecer remover
> skills "aposentadas" ou restos da v6, responda **não**: são as do OpenCode.

---

## Projeto novo

| Etapa | Claude Code | OpenCode |
|-------|-------------|----------|
| Amadurecer a ideia | `/bmad-brainstorming`, `/bmad-forge-idea` | os mesmos |
| Requisitos | `/bmad-agent-pm` | `/bmad-create-prd` |
| Arquitetura e telas | `/bmad-agent-architect`, `/bmad-agent-ux-designer` | `/bmad-architecture`, `/bmad-ux` |
| Dividir em tarefas | `/bmad-agent-po` | `/bmad-create-epics-and-stories` |
| Construir | `/bmad-agent-dev` | `/bmad-build` |
| Revisar | `/bmad-code-review` | `/bmad-code-review` |

Mudança pequena vai direto para "Construir".

## Projeto existente (legado)

Entenda antes de mudar:

1. Confirme que o projeto compila ou roda **antes** de qualquer alteração e anote como.
2. `/bmad-project-context`: registra a tecnologia, os comandos de build e teste e as convenções.
3. `/bmad-code-review`: linha de base de defeitos e dívida técnica.
4. Escreva testes que registrem o comportamento atual da parte que vai mudar.
5. Mude uma coisa por vez: construir, revisar, commit.

Legado em Delphi ou Object Pascal: comece por `/bmad-agent-delphi` (diagnóstico de versão,
framework, dependências e codificação dos fontes).

Passo a passo sem jargão: [`implementation-playbook.md`](implementation-playbook.md)
(escrito com os comandos da v6; no Claude Code use a tabela acima).

---

## Especialistas

| Assunto | Comando |
|---------|---------|
| Object Pascal (Lazarus/Free Pascal e Delphi) | `/bmad-agent-objectpascal` |
| Delphi 7 a 13, VCL e FireMonkey | `/bmad-agent-delphi` |
| APIs e serviços em Pascal (Horse) | `/bmad-agent-pascal-services` |
| Angular 21 | `/bmad-agent-angular21` |
| Java 21 | `/bmad-agent-java21` |
| Terminal Windows | `/bmad-agent-windows` |
| Terminal Linux | `/bmad-agent-linux` |
| Explicações claras, diagramas e vídeos (ASD-STE100) | `/asd-ste100` |

## Problemas no terminal

Rode o diagnóstico, que só lê, e chame o especialista do seu sistema:

```bash
bash _bmad-output/scripts/diagnostico-linux.sh      # depois: /bmad-agent-linux
```

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File _bmad-output\scripts\diagnostico-windows.ps1   # depois: /bmad-agent-windows
```

A saída tem dados da sua máquina: não a publique.

---

## Opcionais

- **Loop sem supervisão** (`bmad-loop`, só Claude Code, experimental): executa comandos **sem
  pedir aprovação**. Leia a seção em [`orchestrators-guide.md`](orchestrators-guide.md) antes.
- **Impeccable** (revisão de telas): já vem com a skill; para os avisos automáticos,
  `npx impeccable install -y --providers=claude,opencode --scope=project`.
- **Superpowers** (testes primeiro, depuração): `claude plugin install
  superpowers@claude-plugins-official`.
- **Orquestradores** (BMad, Waves, CrewAI): [`orchestrators-guide.md`](orchestrators-guide.md).

## Contribuindo com esta base

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Skills próprias mudam nas **duas** árvores (`.claude/skills/` e `.agents/skills/`). Não rode o
instalador da v6 aqui. Regras completas: [`AGENTS.md`](../AGENTS.md).

## Referências

| Documento | Para quê |
|-----------|----------|
| [`orchestrators-guide.md`](orchestrators-guide.md) | Qual orquestrador usar e o que funciona em cada agente |
| [`implementation-playbook.md`](implementation-playbook.md) | Passo a passo detalhado, projeto novo e legado |
| [`bmad-project-lifecycle-guide.md`](bmad-project-lifecycle-guide.md) | As cinco fases e a rotina |
| [`project-replication-guide.md`](project-replication-guide.md) | Preparar uma máquina em detalhe |
| [`tools-registry.md`](tools-registry.md) | Inventário de ferramentas e versões |
| [`coolify-deploy-guide.md`](coolify-deploy-guide.md) | Publicação em produção |
| [`scripts/README.md`](scripts/README.md) | Scripts de instalação |
| [`../licencas/README.md`](../licencas/README.md) | Licenças do projeto, dependências, ferramentas e exceções |
