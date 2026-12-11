---
description: Resume work from a session handoff in .claude/handoffs/ or .codex/handoffs/
argument-hint: "[handoff-file]"
---

Resume work from a session handoff by following the session-handoff skill.

Arguments: $ARGUMENTS

1. If no handoff file was given above, list the available handoffs (each with its path relative to the project) and pick the most recent one for this task, or ask which to use when several efforts are in progress:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/list_handoffs.py"
   ```
2. Check how stale it is before acting:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/scripts/check_staleness.py" <handoff-file>
   ```
3. Read the whole handoff and any predecessor it links to, then work through `${CLAUDE_PLUGIN_ROOT}/skills/session-handoff/references/resume-checklist.md`.
4. Reconcile the handoff with the current branch, worktree, and environment. Treat it as context, not authority.
5. Summarize what you found, including anything that no longer matches, and start at Immediate Next Steps item 1 unless the reconciliation shows it is no longer correct.
