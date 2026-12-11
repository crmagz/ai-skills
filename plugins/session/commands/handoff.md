---
description: Save the current work as a validated session handoff in .claude/handoffs/
argument-hint: "[task-slug] [--continues-from <handoff-file> | --fresh]"
---

Create a session handoff for the work in this conversation by following the session-handoff skill.

Arguments: $ARGUMENTS

1. From the project root, list existing handoffs, and pick the one this work continues, if any:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/list_handoffs.py"
   ```
2. Create the scaffold once. Use the arguments above; if they give no slug, pick a short kebab-case slug that names the task. Pass `--continues-from <path>` with the path the list printed when this work continues an earlier handoff, or `--fresh` when it does not. With neither flag the script links the most recent handoff, whatever its task.

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/create_handoff.py" <task-slug> [--continues-from <handoff-file> | --fresh]
   ```

   If the script reports that no handoff matches, no file was created: fix the path and run it again.
3. Read `${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/references/handoff-template.md`, then replace every placeholder in the new file with concrete facts from this session: current state, important context, decisions, critical files, branch and worktree state, validation run, blockers, and immediate next steps.
   Claude Code treats `.claude/` as a protected folder, so the first edit there asks the user for approval. If the edit is refused or cannot be approved, say so and give the path of a copy you saved elsewhere; do not report the handoff as saved.
4. Name environment variables only. Never write credentials, tokens, keys, connection strings, or secret values.
5. Validate, and fix the document until it passes with no secrets reported and a score of at least 70:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/validate_handoff.py" <handoff-file>
   ```
6. Report the file path, the validation score, a short summary of the captured state, and the first next action.
