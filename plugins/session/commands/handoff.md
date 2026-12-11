---
description: Save the current work as a validated session handoff in .claude/handoffs/
argument-hint: "[task-slug] [--continues-from <handoff-file>]"
---

Create a session handoff for the work in this conversation by following the session-handoff skill.

Arguments: $ARGUMENTS

1. From the project root, create the scaffold. Use the arguments above; if they are empty, pick a short kebab-case slug that names the task.

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/create_handoff.py" <task-slug> [--continues-from <handoff-file>]
   ```

   If the script reports existing handoffs for the same effort, pass `--continues-from` with the most relevant one.
2. Read `${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/references/handoff-template.md`, then replace every placeholder in the new file with concrete facts from this session: current state, important context, decisions, critical files, branch and worktree state, validation run, blockers, and immediate next steps.
   Claude Code treats `.claude/` as a protected folder, so the first edit there asks the user for approval. If the edit is refused or cannot be approved, say so and give the path of a copy you saved elsewhere; do not report the handoff as saved.
3. Name environment variables only. Never write credentials, tokens, keys, connection strings, or secret values.
4. Validate, and fix the document until it passes with no secrets reported and a score of at least 70:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/validate_handoff.py" <handoff-file>
   ```
5. Report the file path, the validation score, a short summary of the captured state, and the first next action.
