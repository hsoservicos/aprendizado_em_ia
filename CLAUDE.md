# CLAUDE.md

Claude Code's entry point for this repository. **Claude Code is the primary agent** and the
only one on **BMad 7.3.0** (`.claude/skills/`, 45 skills) with the `bmad-loop` module.
OpenCode and FreeBuff stay on BMad 6.12.4 (`.agents/skills/`). The version rules and the
v6 → v7 command table are at the top of `AGENTS.md` and are binding.

@AGENTS.md

---

## Coding agents

See `AGENTS.md` → *Versões do BMad por agente* and *Coding Agents*. FreeBuff is a
**secondary** agent (no hooks, RTK or loop; mind its data policy) — see
`_bmad-output/tools-registry.md` §3.8.

## Claude Code specifics

- **Skills**: invoke with `/bmad`, `/bmad-agent-dev`, `/bmad-code-review`, the
  technology agents (`/bmad-agent-angular21`, `/bmad-agent-java21`,
  `/bmad-agent-objectpascal`, `/bmad-agent-delphi`,
  `/bmad-agent-pascal-services`, `/bmad-agent-windows`, `/bmad-agent-linux`), etc. — or
  let the model pick.
- **Skill rendering** (never run workflow files directly):
  ```bash
  uv run _bmad/scripts/render_skill.py --project-root "$PWD" --skill .claude/skills/<skill-name>
  ```
  On failure (including a missing `uv`), report the output and HALT.
- **Tooling**: `uv`, `rtk`, `rg`, `gh`, `crewai`, `npx bmad-method` are
  pre-approved in `.claude/settings.json`. All live under `~/.local/bin`
  (except `node`/`npm` via nvm) and must be on `PATH`.
- **RTK**: Bash output is auto-compressed by the `PreToolUse` hook. See
  `@.claude/RTK.md`. For a raw command: `RTK_DISABLED=1 <cmd>`.
- **Impeccable** (design skill + UI anti-pattern detector): skill at
  `.claude/skills/impeccable/`, four helper subagents in `.claude/agents/
  impeccable-*.md`, and hooks in `.claude/settings.local.json`
  (`SessionStart` / `PostToolUse` on Edit|Write / `Stop`) running
  `.claude/skills/impeccable/scripts/impeccable hook`. Invoke as
  `/impeccable <cmd>` (`init`, `document`, `critique`, `audit`, `harden`,
  `polish`, …) or scan from the shell with `npx impeccable detect <dir|url>`.
  Full usage, greenfield/brownfield recipes and the post-BMAD-update restore
  steps live in `@AGENTS.md` → *Impeccable* section. `settings.local.json` is
  gitignored — re-run `npx impeccable install -y --providers=claude,opencode
  --scope=project` on a new machine to get the hooks.
- **Superpowers** (SDLC methodology + 15 skills): user plugin
  `superpowers@claude-plugins-official` (cache
  `~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/`).
  Its `SessionStart` hook injects `skills/using-superpowers/SKILL.md` in
  `<EXTREMELY_IMPORTANT>` (matcher `startup|clear|compact`) — that bootstrap is
  what makes `brainstorming`, `test-driven-development`, `systematic-debugging`,
  etc. auto-trigger. **Precedence with BMAD is binding**: `@AGENTS.md` →
  *Precedence — BMAD × Superpowers × Impeccable*. Short version — BMAD owns the
  SDLC phase; Superpowers owns TDD, root-cause debugging, worktrees, branch
  finish and the verification gate; Impeccable owns design. Never run
  `subagent-driven-development` and `bmad-build-auto` in the same session.
  Telemetry is disabled via `env.SUPERPOWERS_DISABLE_TELEMETRY=1` in
  `.claude/settings.json`. Update with `claude plugin update superpowers`.
- **bmad-loop** (unattended loop, replaces Waves): tool `~/.local/bin/bmad-loop`, skills
  `bmad-loop-*`; hooks are registered per machine by `bmad-loop init` (not tracked here), per-machine
  policy `.bmad-loop/policy.toml`. Preflight: `bmad-loop validate --probes`. Full section:
  `@AGENTS.md` → *bmad-loop*.
- **Per-machine setup** for both agents at once:
  `rtk init -g --auto-patch --opencode`.

## Attribution

End commit messages with:

```
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
```
