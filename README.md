# AI Skills

Generic AI-agent rules and skills for software delivery workflows. The repository is also a Claude Code plugin marketplace, so its skills install as plugins.

## Structure

- `AGENTS.md` contains the generic open source development policy to copy into future repositories.
- `rules/` contains reusable coding, testing, documentation, infrastructure, Git, and pull-request standards.
- `plugins/<plugin>/skills/` contains task-oriented workflows that agents can invoke for common engineering activities, grouped into plugins.
- `.claude-plugin/marketplace.json` lists the plugins for Claude Code.

These files are intentionally organization-neutral. Replace placeholder package scopes, registry URLs, repository owners, ticket systems, documentation URLs, and environment names with the conventions used by the target project.

## Plugins

| Plugin | Skills | Commands |
|--------|--------|----------|
| `session` | `session-handoff` | `/handoff`, `/handoff-resume` |
| `git` | `git-commit`, `git-pull-request` | |
| `docs` | `helm-documentation`, `javascript-typescript-documentation`, `python-documentation`, `yaml-documentation` | |
| `python` | `python-add-endpoint`, `python-add-service` | |
| `cdk` | `cdk-add-resource` | |
| `planning` | `ai-plan`, `ai-adversarial-review` | `/adversarial-review` |

Plugin commands run by their bare name, such as `/handoff` or `/adversarial-review`, as long as no other command uses that name; the namespaced form, such as `/session:handoff`, always works. Skills run as `/<plugin>:<skill>`, for example `/git:git-commit`, and Claude also invokes them on its own when a request matches their description.

## Install in Claude Code

Add the marketplace, then install the plugins you want:

```bash
claude plugin marketplace add crmagz/ai-skills
```

```bash
claude plugin install session@ai-skills
```

Inside a session, the same steps are `/plugin marketplace add crmagz/ai-skills` and `/plugin install session@ai-skills`, or browse with `/plugin`. Restart Claude Code after installing. Plugins carry no pinned version, so each install tracks the repository's latest commit. Pull later changes with `claude plugin marketplace update ai-skills`, then `claude plugin update <plugin>@ai-skills` for each installed plugin, and restart.

To work on the plugins from a local clone, add the clone instead. Relative-path plugins from a local marketplace load in place, so edits apply after a restart:

```bash
claude plugin marketplace add ~/git/ai-skills
```

Check manifests and skills before pushing:

```bash
claude plugin validate .
```

## Session handoffs

`/handoff [task-slug]` writes a handoff to `.claude/handoffs/` in the current project, fills it in from the conversation, and validates it. `/handoff-resume [handoff-file]` lists handoffs, checks staleness, and resumes from one. Both read `.claude/handoffs/` and `.codex/handoffs/`.

Claude Code treats `.claude/` as a protected folder, so it asks before editing the new handoff there. The helper scripts in `plugins/session/skills/session-handoff/scripts/` run on Python 3.9 or newer, including the `python3` that ships with macOS.

## Adversarial review

`/adversarial-review [pull-request | path]` runs the `ai-adversarial-review` skill against a pull request, a path, or the current branch's changes when given no target.

## Codex and other agents

Skills keep their `agents/openai.yaml` metadata. Point Codex, or any agent that reads `SKILL.md` folders, at `plugins/<plugin>/skills/<skill>`. Where a `SKILL.md` refers to `${CLAUDE_SKILL_DIR}`, use that skill's own directory.
