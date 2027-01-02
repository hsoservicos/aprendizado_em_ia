# Help and support for new and legacy projects, with AI agents

[![testes](https://github.com/hsoservicos/aprendizado_em_ia/actions/workflows/testes.yml/badge.svg)](https://github.com/hsoservicos/aprendizado_em_ia/actions/workflows/testes.yml)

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

## How to use it in your project

The base **is not your project**: you download it once and copy its tools into each project, new
or legacy. On Windows, use `python` instead of `python3`.

### Step 0 — prepare (once per machine)

Install Git, Python 3.12+, [uv](https://docs.astral.sh/uv/) and one agent (Claude Code or
OpenCode, with an account or API key from a model provider). Then download the base:

```bash
git clone https://github.com/hsoservicos/aprendizado_em_ia.git
```

### Step 1 — bring the base into the project

**New project:**

```bash
mkdir my-project
git -C my-project init
python3 aprendizado_em_ia/_bmad-output/scripts/adotar-base.py my-project --usuario "Your Name"
```

**Legacy project** (first check that it builds or runs, and that nothing is uncommitted):

```bash
cd /path/to/project
git checkout -b adopt-base
python3 /path/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py . --simular   # dry run
python3 /path/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py . --usuario "Your Name"
```

None of your files is overwritten. The script lists what it kept; check these cases:

| If the project already has | Do this |
|---|---|
| `CLAUDE.md` | add a line with `@AGENTS.md` |
| `AGENTS.md` | copy from the base's `AGENTS.md` the sections *Versões do BMad por agente*, *Perfil do projeto*, *Operação dos terminais*, *Licenciamento* and *Explicações claras* |
| `.claude/settings.json` | compare with the base's and merge what you want |
| `_bmad/` (already uses BMad) | the script **refuses**: update through BMad itself |

Review with `git status` and commit. Undoing the adoption is then reverting one commit.

#### Install only what you use

| Option | Effect | Files |
|---|---|---|
| (none) | everything: Claude Code and OpenCode | 1174 |
| `--agente claude` | only what Claude Code uses | 589 |
| `--agente opencode` | only what OpenCode uses | 642 |
| `--sem-extras` | without Impeccable (design) and Waves (BMad 6 loop) | — |

The smallest install is `--agente claude --sem-extras` (522 files) or
`--agente opencode --sem-extras` (466). Your choice is saved in
`licencas-da-base/instalacao.json`: updating keeps it, and `--agente todos --extras` restores
the full set.

Want to see a complete case first? [**End-to-end example**](docs/exemplo-de-uso.md)
(in Portuguese).

### Removing the base

```bash
python3 /path/to/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /path/to/project --remover --simular
python3 /path/to/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /path/to/project --remover
```

It deletes only what adoption created and you did **not** change; edited files stay and are
listed. This applies to installs made from this version on; undo older ones with Git.

### Step 2 — describe what the project needs

Inside **your** project folder (the questions are in Portuguese):

```bash
python3 _bmad-output/scripts/project-init-questionnaire.py --essencial
```

| At a question | What to do |
|---|---|
| I do not understand | type `?` for the explanation |
| There is a suggestion | `Enter` accepts it |
| I do not know yet | `Enter` skips; it stays `pendente` |
| At the end: *As respostas estão corretas? (s/N)* | answer **`s`** (yes); `Enter` alone leaves the profile pending |

Do not enter passwords, tokens or personal data. The result is `docs/perfil-do-projeto.md`, with
the **recommended specialists** and a roadmap. Later use `--atualizar` (complete),
`--validar` (anything missing?) and `--especialistas` (review the recommendation).

### Step 3 — work with the agent

Open `claude` or `opencode` in the project folder. The first time, Claude Code asks you to trust
the folder: look at what came in before accepting.

| Stage | New project (Claude Code) | Legacy project (Claude Code) | In OpenCode |
|---|---|---|---|
| Start | `/bmad` | `/bmad-project-context` | `/bmad-help` |
| Understand | `/bmad-brainstorming` | `/bmad-code-review` (as it is today) | same |
| Plan | `/bmad-agent-pm`, `/bmad-agent-architect`, `/bmad-agent-po` | tests for current behaviour | `/bmad-create-prd`, `/bmad-architecture`, `/bmad-create-epics-and-stories` |
| Build | `/bmad-agent-dev` | `/bmad-agent-dev`, one change at a time | `/bmad-build` |
| Review | `/bmad-code-review` | `/bmad-code-review` | `/bmad-code-review` |

Example of what to say: *"Read the project profile, explain the next step and wait for my
approval before changing files."* Legacy Delphi or Object Pascal: start with
`/bmad-agent-delphi`.

### Updating later

```bash
git -C /path/aprendizado_em_ia pull
python3 /path/aprendizado_em_ia/_bmad-output/scripts/adotar-base.py /path/to/project
```

This adds what is **new**. An existing file is not replaced: to get the newer version, delete it
in your project, run again and compare with `git diff`.

Optional requirements and troubleshooting: [**Getting started**](_bmad-output/getting-started.md).
Jargon-free walkthrough: [Implementation playbook](_bmad-output/implementation-playbook.md).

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
| `coolify-tg-relay/` | the base's own application (not copied on adoption) |
| `docs/historico/` | records of how the base was built (not copied on adoption) |

## Documentation

| Document | Purpose |
|----------|---------|
| [Getting started](_bmad-output/getting-started.md) | install, adopt and begin |
| [Implementation playbook](_bmad-output/implementation-playbook.md) | step by step for new and legacy |
| [Lifecycle guide](_bmad-output/bmad-project-lifecycle-guide.md) | the five phases and the daily routine |
| [Orchestrators](_bmad-output/orchestrators-guide.md) | BMad, bmad-loop, Waves and CrewAI |
| [Tools registry](_bmad-output/tools-registry.md) | versions, paths and history |
| [Setting up a machine](_bmad-output/scripts/README.md) | detailed installation |
| [Deploying with Coolify](_bmad-output/coolify-deploy-guide.md) | self-hosted deployment |
| [RTK](_bmad-output/rtk-installation-guide.md) | saving tokens on terminal output |

## Contributing

```bash
python3 -m unittest discover -s _bmad-output/scripts/tests
```

Custom skills change in both trees (`.claude/skills/` and `.agents/skills/`). Do not run the
BMad 6 installer inside this repository: it undoes the version 7 setup used by Claude Code.

Full rules in [CONTRIBUTING.md](CONTRIBUTING.md) (Portuguese, with an English note), security
reports in [SECURITY.md](SECURITY.md) and changes in [CHANGELOG.md](CHANGELOG.md).

## License and credits

The project's own content is under the [MIT license](LICENSE). The project rule is to use **only
free or open source components**, with one declared exception: Claude Code, the primary agent, is
proprietary (OpenCode is the MIT alternative), and AI models are third-party services.

The [**license compilation**](licencas/README.md) (in Portuguese) lists what is redistributed,
dependencies, tools and exceptions. This project is not official or endorsed by BMad Code, LLC.

Maintained by **Hsantos**.
