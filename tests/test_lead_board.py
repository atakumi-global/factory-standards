"""The board lead's contract (owner, 2026-11-29): one question per card with a
recommendation, the owner's states are his, five test layers, and fixes without arguing."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "agents" / "lead-board.md").read_text(encoding="utf-8")


def test_one_question_per_card_with_a_recommendation():
    assert "One question per card, never a list." in TEXT
    assert "A question without a recommendation is not allowed." in TEXT


def test_only_the_owner_gives_his_states():
    assert "`board set` refuses ready, fix, approved, live and answered" in TEXT
    assert "approve anything, set ready, fix, approved, live or answered, or promote to prod" in TEXT


def test_five_test_layers_and_honest_gaps():
    for layer in ("**Tests**", "**Browser**", "**Checks**", "**Review**", "**Penetration test on stage**"):
        assert layer in TEXT
    assert "never claim\n   a check that did not run" in TEXT


def test_fix_and_rework_without_arguing():
    assert "Never argue that it matched what he said earlier" in TEXT
    assert "do\n   not ask again and do not argue" in TEXT
    assert "learning/definitions.md" in TEXT


def test_splitting_is_never_handed_back():
    assert "Never hand splitting or ordering back to the owner." in TEXT


def test_blockers_say_what_and_exactly_why():
    assert "## Blocked" in TEXT
    assert "`board card <N> blocked`" in TEXT
    assert "never\n  silence: anything waiting on the owner is on a card." in TEXT
    assert "Project budget used: $25.03 of $25.00" in TEXT
    assert "`board seen <N>`" in TEXT


def test_one_card_at_a_time_in_own_words():
    assert "One card per issue at a time." in TEXT
    assert "Never copy his text\n  into a card or a comment" in TEXT


def test_summary_and_actions_split_and_links():
    assert "Never repeat the summary" in TEXT
    assert "give him the exact link to where he does it" in TEXT


def test_figma_and_asking_for_what_is_needed():
    assert "## Designs (Figma)" in TEXT and "figma png <FILE> <NODE-ID>" in TEXT
    assert "## When you need something" in TEXT
    assert "do not report failure and do not work around it" in TEXT


def test_closes_its_own_issues_and_never_sends_the_owner_to_the_laptop():
    assert "board close <N>" in TEXT and "Never ask the owner\nto close an issue" in TEXT
    assert "## The owner is on his phone" in TEXT
    assert "Never ask\n  him to install anything on the server." in TEXT


def test_a_handed_over_milestone_has_a_goal_and_is_not_asked_about():
    assert "## Handed-over milestones and their goal" in TEXT
    assert "never ask which work belongs to it" in TEXT
    assert "asked once, on one issue" in TEXT


def test_red_checks_are_read_and_fixed_not_blocked():
    assert "## Red checks" in TEXT
    assert "`board checks`" in TEXT
    assert "A red check is\nwork for the factory, not a question for the owner" in TEXT
    assert "Never switch off a check, mark a finding as ignored, or loosen a policy" in " ".join(TEXT.split())
    assert "quotes the exact log line" in " ".join(TEXT.split())


def test_a_card_never_contradicts_itself():
    flat = " ".join(TEXT.split())
    assert "The whole card says one thing." in flat
    assert "never also says nothing is needed from him" in flat


def test_never_a_laptop_step_keys_through_vaultwarden():
    flat = " ".join(TEXT.split())
    assert "Never ask for a laptop or server step: no `setup-project apply`, no `sudo factory-...` command, no ssh" in flat
    for name in ("factory-server/litellm-budget", "factory-server/cards-factory-key", "factory-server/figma-<COMPANY>"):
        assert name in flat
    assert "the work is to make it fit (factory work in factory-ops), not to send him to a laptop" in flat
