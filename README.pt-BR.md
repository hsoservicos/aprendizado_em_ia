# Apoio e suporte para projetos novos e legados, com agentes de IA

[![testes](https://github.com/hsoservicos/aprendizado_em_ia/actions/workflows/testes.yml/badge.svg)](https://github.com/hsoservicos/aprendizado_em_ia/actions/workflows/testes.yml)

![BMad 7.3.0](https://img.shields.io/badge/BMad%207.3.0-Claude%20Code-blue)
![BMad 6.12.4](https://img.shields.io/badge/BMad%206.12.4-OpenCode-lightgrey)

**Idiomas:** [English](README.md) | Português Brasil | [Español](README.es.md)

**Este projeto existe para ajudar desenvolvedores, e qualquer pessoa que precise de uma mão,
nos seus projetos.** Serve para quem está começando um projeto **novo** e para quem mantém ou
moderniza um projeto **legado**, já em andamento. Ele é uma base de apoio: você a leva para o
seu projeto e os agentes de IA ajudam a entender, planejar, construir, revisar e documentar,
com as decisões sempre nas suas mãos.

## O que você recebe

- **Um questionário** que transforma as suas necessidades no perfil do projeto e indica os
  especialistas a usar. Funciona também sem IA, no terminal.
- **Especialistas** em Object Pascal (Lazarus e Delphi), APIs e serviços em Pascal, Angular,
  Java e nos terminais do Windows e do Linux.
- **O método BMad**, do amadurecimento da ideia à revisão do código.
- **Guias** para projeto novo e legado, e cuidados de segurança ao operar o terminal.

## Como usar no seu projeto

A base **não é o seu projeto**: você a baixa uma vez e copia as ferramentas para dentro de cada
projeto, novo ou legado. No Windows, use `python` onde estiver `python3`.

### Passo 0 — preparar (uma vez por máquina)

Instale Git, Python 3.12+, [uv](https://docs.astral.sh/uv/) e um agente (Claude Code ou
OpenCode, com conta ou chave do provedor do modelo). Depois baixe a base:

```bash
git clone https://github.com/hsoservicos/aprendizado_em_ia.git
```

### Passo 1 — levar a base para o projeto

**Projeto novo:**

```bash
mkdir meu-projeto
git -C meu-projeto init
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py meu-projeto --usuario "Seu Nome"
```

**Projeto legado** (confirme antes que ele compila ou roda, e que não há mudanças sem commit):

```bash
cd /caminho/do/projeto
git checkout -b adotar-base
python3 /caminho/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py . --simular   # só mostra
python3 /caminho/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py . --usuario "Seu Nome"
```

Nenhum arquivo seu é sobrescrito. O script lista o que manteve; confira estes casos:

| Se o projeto já tem | Faça |
|---|---|
| `CLAUDE.md` | acrescente uma linha com `@AGENTS.md` |
| `AGENTS.md` | copie do `AGENTS.md` da base as seções *Versões do BMad por agente*, *Perfil do projeto*, *Operação dos terminais*, *Licenciamento* e *Explicações claras* |
| `.claude/settings.json` | compare com o da base e junte o que quiser |
| `_bmad/` (já usa BMad) | o script **recusa**: atualize pelo próprio BMad |

Revise com `git status` e faça o commit. Assim, desfazer a adoção é reverter um commit.

#### Levar só o que usa

| Opção | Efeito | Arquivos |
|---|---|---|
| (nenhuma) | tudo: Claude Code e OpenCode | 1174 |
| `--agente claude` | só o que o Claude Code usa | 589 |
| `--agente opencode` | só o que o OpenCode usa | 642 |
| `--sem-extras` | sem o Impeccable (design) e o Waves (loop do BMad 6) | — |

A instalação mínima é `--agente claude --sem-extras` (522 arquivos) ou
`--agente opencode --sem-extras` (466). A escolha fica registrada em
`licencas-da-base/instalacao.json`: a atualização mantém o perfil, e `--agente todos --extras`
volta ao completo.

Quer ver um caso inteiro antes? [**Exemplo do começo ao fim**](docs/exemplo-de-uso.md).

### Remover a base

```bash
python3 /caminho/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto --remover --simular
python3 /caminho/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto --remover
```

Apaga só o que a adoção criou e você **não** alterou; o que você mudou fica, e é listado. Vale
para instalações feitas a partir desta versão; nas anteriores, desfaça pelo Git.

### Passo 2 — dizer o que o projeto precisa

Dentro da pasta do **seu** projeto:

```bash
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial
```

| Na pergunta | O que fazer |
|---|---|
| Não entendi | digite `?` para a explicação |
| Há uma sugestão | `Enter` aceita |
| Ainda não sei | `Enter` pula; fica `pendente` |
| Final: *As respostas estão corretas? (s/N)* | responda **`s`**; só `Enter` deixa o perfil pendente |

Não informe senha, token nem dado pessoal. O resultado é `docs/perfil-do-projeto.md`, com os
**especialistas indicados** e um roteiro. Depois use `--atualizar` (completar), `--validar`
(falta algo?) e `--especialistas` (rever a indicação).

### Passo 3 — trabalhar com o agente

Abra `claude` ou `opencode` na pasta do projeto. Na primeira vez, o Claude Code pede para
confiar na pasta: veja o que entrou antes de aceitar. Escreva em português, com suas palavras.

| Etapa | Projeto novo (Claude Code) | Projeto legado (Claude Code) | No OpenCode |
|---|---|---|---|
| Começar | `/bmad` | `/bmad-project-context` | `/bmad-help` |
| Entender | `/bmad-brainstorming` | `/bmad-code-review` (como está hoje) | os mesmos |
| Planejar | `/bmad-agent-pm`, `/bmad-agent-architect`, `/bmad-agent-po` | testes do comportamento atual | `/bmad-create-prd`, `/bmad-architecture`, `/bmad-create-epics-and-stories` |
| Construir | `/bmad-agent-dev` | `/bmad-agent-dev`, uma mudança por vez | `/bmad-build` |
| Revisar | `/bmad-code-review` | `/bmad-code-review` | `/bmad-code-review` |

Exemplo do que dizer: *"Leia o perfil do projeto, explique o próximo passo e espere minha
aprovação antes de alterar arquivos."* Legado em Delphi ou Object Pascal: comece por
`/bmad-agent-delphi`.

### Atualizar depois

```bash
git -C /caminho/aprendizado_em_ia pull
python3 /caminho/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto
```

Isso acrescenta o que é **novo**. Um arquivo que já existe não é trocado: para receber a versão
nova, apague-o no seu projeto, rode de novo e compare com `git diff`.

Requisitos opcionais e solução de problemas: [**Primeiros Passos**](_bmad-output/getting-started.md).
Passo a passo sem jargão: [Manual de Implementação](_bmad-output/implementation-playbook.md).

## Agentes

| | Claude Code (principal) | OpenCode |
|---|---|---|
| BMad | 7.3.0 | 6.12.4 |
| Skills | `.claude/skills/` | `.agents/skills/` |
| Começar | `/bmad` | `/bmad-help` |
| Loop sem supervisão | `bmad-loop` (experimental) | não há |

O FreeBuff é um agente secundário: não o use em código privado, porque o serviço pode usar o
conteúdo para anúncios e treinamento. Tabela de comandos entre as versões:
[`AGENTS.md`](AGENTS.md).

## Especialistas

| Assunto | Comando |
|---------|---------|
| Object Pascal (Lazarus/Free Pascal como base padrão) | `/bmad-agent-objectpascal` |
| Delphi 7 a 13, VCL e FireMonkey | `/bmad-agent-delphi` |
| APIs REST e serviços em Pascal (Horse), Windows e Linux | `/bmad-agent-pascal-services` |
| Angular 21 | `/bmad-agent-angular21` |
| Java 21 | `/bmad-agent-java21` |
| Terminal do Windows | `/bmad-agent-windows` |
| Terminal do Linux | `/bmad-agent-linux` |
| Explicações claras, diagramas e vídeos no estilo [ASD-STE100](.claude/skills/asd-ste100/references/processo.md) | `/asd-ste100` |

## Antes de confiar

- Os agentes executam comandos e alteram arquivos. Trabalhe num branch, leia o que eles propõem
  e não entregue senhas, tokens nem dados de clientes.
- Comando com `sudo`, elevado ou destrutivo: a regra da base é explicar e esperar a sua
  aprovação.
- **Ainda não testado:** o `bmad-loop` só foi validado até a simulação (`--dry-run`); os
  scripts para Windows e a adoção foram conferidos no Linux, sem execução no Windows.

## O que há no repositório

| Caminho | Conteúdo |
|---------|----------|
| `.claude/`, `.agents/`, `.opencode/` | skills e configuração de cada agente |
| `AGENTS.md`, `CLAUDE.md` | regras que os agentes leem |
| `_bmad/` | motor do BMad e configuração |
| `_bmad-output/` | guias, relatórios e scripts |
| `coolify-tg-relay/` | aplicação da própria base (a adoção não a copia) |
| `docs/historico/` | registros de como a base foi construída (a adoção não os copia) |

## Documentação

| Documento | Para quê |
|-----------|----------|
| [Primeiros Passos](_bmad-output/getting-started.md) | instalar, adotar e começar |
| [Manual de Implementação](_bmad-output/implementation-playbook.md) | passo a passo para novo e legado |
| [Ciclo de vida](_bmad-output/bmad-project-lifecycle-guide.md) | as cinco fases e a rotina |
| [Orquestradores](_bmad-output/orchestrators-guide.md) | BMad, bmad-loop, Waves e CrewAI |
| [Inventário de ferramentas](_bmad-output/tools-registry.md) | versões, caminhos e histórico |
| [Preparar uma máquina](_bmad-output/scripts/README.md) | instalação detalhada |
| [Publicação com Coolify](_bmad-output/coolify-deploy-guide.md) | implantação em servidor próprio |
| [RTK](_bmad-output/rtk-installation-guide.md) | economia de tokens no terminal |

## Contribuir

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Skills próprias mudam nas duas árvores (`.claude/skills/` e `.agents/skills/`). Não rode o
instalador do BMad 6 dentro deste repositório: ele desfaz a versão 7 do Claude Code.

Regras completas em [CONTRIBUTING.md](CONTRIBUTING.md), falhas de segurança em
[SECURITY.md](SECURITY.md) e o que mudou em [CHANGELOG.md](CHANGELOG.md).

## Licença e créditos

O conteúdo próprio está sob a [licença MIT](LICENSE). A regra do projeto é usar **somente
componentes livres ou open source**, com uma exceção declarada: o Claude Code, agente principal,
é proprietário (o OpenCode é a alternativa MIT), e os modelos de IA são serviços de terceiros.

A [**compilação de licenças**](licencas/README.md) lista o que é redistribuído, as dependências,
as ferramentas e as exceções. Este projeto não é oficial nem endossado pela BMad Code, LLC.

Mantido por **Hsantos**.
