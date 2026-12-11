"""Storage helpers for handoffs shared by Claude Code and Codex.

New handoffs are written to ``.claude/handoffs/``. Handoffs in
``.codex/handoffs/`` are still discovered so history created by Codex
remains usable.
"""

from __future__ import annotations

from pathlib import Path

HANDOFF_PARENTS = (".claude", ".codex")


def primary_handoffs_dir(project_path: str) -> Path:
    """Return the write location for new handoffs."""

    return Path(project_path) / ".claude" / "handoffs"


def handoff_dirs(project_path: str) -> list[Path]:
    """Return readable handoff locations, primary location first."""

    project = Path(project_path)
    return [project / parent / "handoffs" for parent in HANDOFF_PARENTS]


def project_root_for_handoff(handoff_path: str | Path) -> Path:
    """Infer the repository root from either supported handoff location."""

    path = Path(handoff_path).resolve()
    if path.parent.name == "handoffs" and path.parent.parent.name in HANDOFF_PARENTS:
        return path.parent.parent.parent
    return path.parent
