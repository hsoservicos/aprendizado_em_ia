# Help and support for new and legacy projects, with AI agents

![BMad 7.3.0](https://img.shields.io/badge/BMad%207.3.0-Claude%20Code-blue)
![BMad 6.12.4](https://img.shields.io/badge/BMad%206.12.4-OpenCode-lightgrey)

**Languages:** English | [Português Brasil](README.pt-BR.md) | [Español](README.es.md)

**This project exists to help developers, and anyone else who needs a hand, with their
projects.** It is for people starting a **new** project and for people maintaining or
modernizing a **legacy** one that is still being worked on. It is a support base: you bring it
into your project, and AI agents help you understand, plan, build, review and document, while
the decisions stay yours.

> The agents are configured to answer in Brazilian Portuguese, and the detailed guides are
> written in Portuguese.

## What you get

- **A questionnaire** that turns your needs into a project profile and names the specialists to
  use. It also works without AI, in the terminal.
- **Specialists** for Object Pascal (Lazarus and Delphi), Pascal APIs and services, Angular,
  Java, and for Windows and Linux terminals.
- **The BMad method**, from shaping the idea to reviewing the code.
- **Guides** for new and legacy projects, and safety rules for operating the terminal.

## Get started

You need Git, Python 3.12+, [uv](https://docs.astral.sh/uv/) and one agent: Claude Code or
OpenCode (both require an account or an API key from a model provider).

```bash
# 1. download the base once
git clone https://github.com/hsoservicos/aprendizado_em_ia.git

# 2. bring it into your project, new or existing (nothing of yours is overwritten)
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /path/to/project --simular   # dry run
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /path/to/project --usuario "Your Name"

# 3. inside your project, describe what you need
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial

# 4. open the agent
claude      # first command: /bmad
opencode    # first command: /bmad-help
```

On Windows, use `python` instead of `python3`. Full walkthrough, requirements and optional
tools: [**Getting started**](_bmad-output/getting-started.md).

## Which is your case?

| | New project | Legacy project |
|---|---|---|
| Start by | shaping the idea and writing requirements | checking it builds and capturing its context |
| Commands | `/bmad-brainstorming`, `/bmad-agent-pm` (OpenCode: `/bmad-create-prd`) | `/bmad-project-context`, `/bmad-code-review` |
| Then | architecture, tasks, build, review | tests for current behaviour, small changes, review |

Jargon-free details: [Implementation playbook](_bmad-output/implementation-playbook.md).

## Agents

| | Claude Code (primary) | OpenCode |
|---|---|---|
| BMad | 7.3.0 | 6.12.4 |
| Skills | `.claude/skills/` | `.agents/skills/` |
| Start with | `/bmad` | `/bmad-help` |
| Unattended loop | `bmad-loop` (experimental) | none |

FreeBuff is a secondary agent: do not use it on private code, since the service may use content
for ads and training. Command mapping between versions: [`AGENTS.md`](AGENTS.md).

## Specialists

| Subject | Command |
|---------|---------|
| Object Pascal (Lazarus/Free Pascal by default) | `/bmad-agent-objectpascal` |
| Delphi 7 to 13, VCL and FireMonkey | `/bmad-agent-delphi` |
| REST APIs and services in Pascal (Horse), Windows and Linux | `/bmad-agent-pascal-services` |
| Angular 21 | `/bmad-agent-angular21` |
| Java 21 | `/bmad-agent-java21` |
| Windows terminal | `/bmad-agent-windows` |
| Linux terminal | `/bmad-agent-linux` |
| Clear explanations, diagrams and videos in the [ASD-STE100](.claude/skills/asd-ste100/references/processo.md) style | `/asd-ste100` |

## Before you rely on it

- Agents run commands and change files. Work on a branch, read what they propose, and do not
  hand them passwords, tokens or customer data.
- For `sudo`, elevated or destructive commands, the rule in this base is to explain and wait for
  your approval.
- **Not tested yet:** `bmad-loop` was only validated up to its dry run; the Windows scripts and
  the adoption script were checked on Linux, not run on Windows.

## What is in the repository

| Path | Content |
|------|---------|
| `.claude/`, `.agents/`, `.opencode/` | skills and settings for each agent |
| `AGENTS.md`, `CLAUDE.md` | rules the agents read |
| `_bmad/` | BMad engine and configuration |
| `_bmad-output/` | guides, reports and scripts |
| `app/`, `coolify-tg-relay/` | the base's own applications (not copied on adoption; `app/` is not deployed and has open defects) |

## Documentation

| Document | Purpose |
|----------|---------|
| [Getting started](_bmad-output/getting-started.md) | install, adopt and begin |
| [Implementation playbook](_bmad-output/implementation-playbook.md) | step by step for new and legacy |
| [Lifecycle guide](_bmad-output/bmad-project-lifecycle-guide.md) | the five phases and the daily routine |
| [Orchestrators](_bmad-output/orchestrators-guide.md) | BMad, bmad-loop, Waves and CrewAI |
| [Tools registry](_bmad-output/tools-registry.md) | versions, paths and history |
| [Setting up a machine](_bmad-output/project-replication-guide.md) | detailed installation |
| [Deploying with Coolify](_bmad-output/coolify-deploy-guide.md) | self-hosted deployment |
| [RTK](_bmad-output/rtk-installation-guide.md) | saving tokens on terminal output |

## Contributing

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Custom skills change in both trees (`.claude/skills/` and `.agents/skills/`). Do not run the
BMad 6 installer inside this repository: it undoes the version 7 setup used by Claude Code.

## License and credits

The project's own content is under the [MIT license](LICENSE). The project rule is to use **only
free or open source components**, with one declared exception: Claude Code, the primary agent, is
proprietary (OpenCode is the MIT alternative), and AI models are third-party services.

The [**license compilation**](licencas/README.md) (in Portuguese) lists what is redistributed,
dependencies, tools and exceptions. This project is not official or endorsed by BMad Code, LLC.

Maintained by **Hsantos**.
