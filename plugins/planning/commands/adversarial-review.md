---
description: Adversarial correctness and completeness review of local changes or a GitHub pull request
argument-hint: "[pull-request-url-or-number | path | blank for the current diff]"
---

Run an adversarial review by following the ai-adversarial-review skill in full: `${CLAUDE_PLUGIN_ROOT}/skills/ai-adversarial-review/SKILL.md`. Read it before starting.

Target: $ARGUMENTS

- If the target is a pull request URL or number, review that pull request.
- If it is a path, review that part of the codebase.
- If it is blank, review the current branch's changes against its base, including uncommitted work.

Review only correctness and completeness. Ask before submitting comments to a pull request or changing files outside the review's scope.
