"""The Query Contract must give one search order for a component bug in a known stack."""
import unittest
from pathlib import Path

ROOT = next((
    p for p in Path(__file__).resolve().parents
    if (p / "src/ui-ux-pro-max/templates/base/skill-content.md").exists()
), None)
FILES = ([
    ROOT / "src/ui-ux-pro-max/templates/base/skill-content.md",
    ROOT / ".claude" / "skills" / "ui-ux-pro-max" / "SKILL.md",
] if ROOT is not None else [])
RULE = (
    "For a component bug in a known stack, run the `--domain` search "
    "from item 2 first, then `--stack` for implementation details."
)


def test_component_bug_in_known_stack_runs_domain_first():
    if ROOT is None:
        import pytest
        pytest.skip(
            "This upstream contract test requires source skill files that are not "
            "included in the standalone skill."
        )
    for path in FILES:
        text = path.read_text(encoding="utf-8")
        assert RULE in text, path
        assert "add a separate domain search only for a distinct design concern" not in text, path
