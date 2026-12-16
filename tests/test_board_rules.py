"""The three documents a board project's agents load together must agree (factory audit,
2026-12-05: two rule sets contradicted each other on promotion, CI, Plane and the laptop).

lead-board.md (the lead), worker-board.md (workers) and AGENTS.board.md (both) are read as
one set. Each test names a contradiction that happened, so it cannot come back unnoticed."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = {name: (ROOT / "agents" / name).read_text(encoding="utf-8")
        for name in ("lead-board.md", "worker-board.md", "AGENTS.board.md")}
FLAT = {name: " ".join(text.replace("\n> ", "\n").split()) for name, text in DOCS.items()}
ALL = " ".join(FLAT.values())

# The board's commands (factory-ops tools/agent-host/factory-board, its usage text).
BOARD_COMMANDS = {"next", "list", "due", "get", "comment", "set", "close", "create", "card", "seen", "start",
                  "plan", "report", "end-run", "promote-stage", "checks", "sync"}


def test_no_plane_instructions():
    for name, flat in FLAT.items():
        for m in re.finditer(r"[Pp]lane", flat):
            around = flat[max(0, m.start() - 80): m.end() + 80]
            assert ("Plane projects use" in around or "no Plane" in around or "Plane edition" in around
                    or "text about Plane" in around), f"{name} instructs Plane: ...{around}..."
    assert "plane get" not in ALL and "plane state" not in ALL and "In Review" not in ALL


def test_promotion_has_one_rule():
    assert "never promotes" not in ALL.lower()
    assert "Only the lead starts the promotion from `dev` to `stage`, and only through `board promote-stage <N>`" in FLAT["AGENTS.board.md"]
    assert "`board promote-stage <N>`" in FLAT["lead-board.md"]
    assert "promote" in FLAT["worker-board.md"] and "push `stage` or `prod`, promote" in FLAT["worker-board.md"]
    assert "Staging is the end station" in FLAT["AGENTS.board.md"] or "staging is the end station" in FLAT["AGENTS.board.md"]
    assert "live card" not in FLAT["lead-board.md"] or "never put out a live card" in FLAT["lead-board.md"]


def test_no_agent_edits_ci_and_nobody_is_told_to():
    assert "broken workflow file" not in ALL
    assert "fix the workflow" not in ALL.lower()
    assert "No agent edits CI workflows" in FLAT["AGENTS.board.md"]
    for name in ("lead-board.md", "worker-board.md"):
        assert "edit CI workflows, scanner configuration" in FLAT[name], name


def test_nobody_is_sent_to_a_laptop():
    for phrase in ("run setup-project apply", "then run setup-project", "sudo factory-board setup", "ssh macgyver"):
        assert phrase not in ALL.lower(), phrase
    assert "factory/figma-semper-semper" not in ALL           # an item name the server does not read


def test_only_checks_the_server_can_run_are_promised():
    for tool in ("OWASP", "ZAP", "Nuclei", "axe", "penetration test"):
        assert not re.search(r"(?<![A-Za-z])" + re.escape(tool) + r"(?![A-Za-z])", ALL), tool


def test_budget_errors_end_the_run_everywhere():
    for name in FLAT:
        assert "422" in FLAT[name] and "429" in FLAT[name], name
    assert "Do not retry" in FLAT["AGENTS.board.md"]


def test_every_board_command_used_exists():
    used = set(re.findall(r"`board ([a-z-]+)", ALL)) | set(re.findall(r"^board ([a-z-]+)", "\n".join(DOCS.values()), re.M))
    assert used <= BOARD_COMMANDS, used - BOARD_COMMANDS
    assert {"next", "plan", "report", "end-run"} <= used


def test_the_worker_brief_points_to_the_board_worker_rules():
    brief = DOCS["lead-board.md"].split("## Worker brief")[1]
    assert "worker-board.md" in brief and "worker.md" not in brief.replace("worker-board.md", "")
    assert "board report <N> <k> ok|failed" in brief


def test_the_wake_up_interval_is_stated_once_and_right():
    assert "every 2 minutes" not in FLAT["lead-board.md"]
    assert "starts you every minute" in FLAT["lead-board.md"]
