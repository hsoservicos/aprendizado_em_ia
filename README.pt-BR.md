# Apoio e suporte para projetos novos e legados, com agentes de IA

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

## Começar

Você precisa de Git, Python 3.12+, [uv](https://docs.astral.sh/uv/) e de um agente: Claude Code
ou OpenCode (ambos exigem conta ou chave do provedor do modelo).

```bash
# 1. baixe a base uma vez
git clone https://github.com/hsoservicos/aprendizado_em_ia.git

# 2. leve-a para o seu projeto, novo ou existente (nada seu é sobrescrito)
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto --simular
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /caminho/do/projeto --usuario "Seu Nome"

# 3. dentro do seu projeto, conte o que você precisa
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial

# 4. abra o agente
claude      # primeiro comando: /bmad
opencode    # primeiro comando: /bmad-help
```

No Windows, use `python` no lugar de `python3`. O passo a passo completo, com requisitos e
opcionais, está em [**Primeiros Passos**](_bmad-output/getting-started.md).

## Qual é o seu caso?

| | Projeto novo | Projeto legado |
|---|---|---|
| Comece por | amadurecer a ideia e definir requisitos | confirmar que compila e registrar o contexto |
| Comandos | `/bmad-brainstorming`, `/bmad-agent-pm` (OpenCode: `/bmad-create-prd`) | `/bmad-project-context`, `/bmad-code-review` |
| Depois | arquitetura, tarefas, construção, revisão | testes do comportamento atual, mudanças pequenas, revisão |

Detalhes sem jargão: [Manual de Implementação](_bmad-output/implementation-playbook.md).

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
| `app/`, `coolify-tg-relay/` | aplicações da própria base (a adoção não as copia; `app/` não está publicada e tem defeitos abertos) |

## Documentação

| Documento | Para quê |
|-----------|----------|
| [Primeiros Passos](_bmad-output/getting-started.md) | instalar, adotar e começar |
| [Manual de Implementação](_bmad-output/implementation-playbook.md) | passo a passo para novo e legado |
| [Ciclo de vida](_bmad-output/bmad-project-lifecycle-guide.md) | as cinco fases e a rotina |
| [Orquestradores](_bmad-output/orchestrators-guide.md) | BMad, bmad-loop, Waves e CrewAI |
| [Inventário de ferramentas](_bmad-output/tools-registry.md) | versões, caminhos e histórico |
| [Preparar uma máquina](_bmad-output/project-replication-guide.md) | instalação detalhada |
| [Publicação com Coolify](_bmad-output/coolify-deploy-guide.md) | implantação em servidor próprio |
| [RTK](_bmad-output/rtk-installation-guide.md) | economia de tokens no terminal |

## Contribuir

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Skills próprias mudam nas duas árvores (`.claude/skills/` e `.agents/skills/`). Não rode o
instalador do BMad 6 dentro deste repositório: ele desfaz a versão 7 do Claude Code.

## Licença e créditos

O conteúdo próprio está sob a [licença MIT](LICENSE). A regra do projeto é usar **somente
componentes livres ou open source**, com uma exceção declarada: o Claude Code, agente principal,
é proprietário (o OpenCode é a alternativa MIT), e os modelos de IA são serviços de terceiros.

A [**compilação de licenças**](licencas/README.md) lista o que é redistribuído, as dependências,
as ferramentas e as exceções. Este projeto não é oficial nem endossado pela BMad Code, LLC.

Mantido por **Hsantos**.
