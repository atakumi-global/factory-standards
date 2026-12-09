"""Board projects (GitHub issues, cards app) get templates without Plane (owner, 2026-12-10)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"
BOARD = TEMPLATES / "board"


def board_files():
    return sorted(p for p in BOARD.rglob("*") if p.is_file())


def test_every_board_file_overrides_a_template():
    for f in board_files():
        assert (TEMPLATES / f.relative_to(BOARD)).is_file(), f


def test_board_templates_never_mention_plane():
    for f in board_files():
        text = f.read_text(encoding="utf-8").lower()
        assert "plane" not in text, f
        assert "work item" not in text and "work-item" not in text, f


def test_every_template_mentioning_plane_has_a_board_edition():
    for f in sorted(TEMPLATES.rglob("*")):
        if not f.is_file() or BOARD in f.parents or f.name == "plane.json":
            continue
        if "plane" in f.read_text(encoding="utf-8").lower():
            assert (BOARD / f.relative_to(TEMPLATES)).is_file(), f"{f} mentions Plane but has no board edition"


def test_board_agents_loads_the_board_standard():
    text = (BOARD / "AGENTS.md").read_text(encoding="utf-8")
    assert "AGENTS.board.md" in text and "AGENTS.shared.md" not in text
    assert "installed with the agent runtime" in text
    assert "factory-standards:begin" not in text


def test_board_constitution_keeps_owner_approval_and_board_rules():
    text = " ".join((BOARD / "CONSTITUTION.md").read_text(encoding="utf-8").split())
    assert "Only the owner approves." in text
    assert "The board is the source of truth" in text
    assert "no agent pushes or promotes to production" in text
    assert "Article IX" in text and "Article X" in text
    assert "{{zdr | standard}}" in text and "{{IDENTIFIER}}" in text


def test_board_codeowners_drops_plane_json_and_keeps_the_rest():
    board = (BOARD / "CODEOWNERS").read_text(encoding="utf-8").splitlines()
    plane = (TEMPLATES / "CODEOWNERS").read_text(encoding="utf-8").splitlines()
    assert [l for l in plane if ".plane.json" not in l] == board
