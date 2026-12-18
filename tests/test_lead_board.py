"""The board lead's contract (owner, 2026-11-29, 2026-12-05): one step per run that ends with
board end-run, one question per card with a recommendation, the owner's states are his, and
fixes without arguing."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = (ROOT / "agents" / "lead-board.md").read_text(encoding="utf-8")
FLAT = " ".join(TEXT.split())


def test_one_run_one_step_then_end():
    assert "A run does one step on one issue and then ends with `board end-run`" in FLAT
    assert "You never wait: not for the owner, not for workers." in FLAT
    assert "wait in a run for workers or for the owner; leave a run without `board end-run`" in FLAT
    assert "1. `board next`. One call:" in FLAT


def test_the_lead_reads_what_the_step_needs_once():
    assert "### Read what the step needs, once (owner, 2026-12-09)" in FLAT
    assert "The repository's `AGENTS.md` and these rules are already in your session. Do not read them again." in FLAT
    assert "read everything" not in FLAT


def test_workers_fix_first_and_the_lead_investigates_a_second_failure():
    assert "Only when the same part fails a second time, investigate yourself" in FLAT


def test_building_is_planned_and_comes_back():
    assert "`board plan <N> <PARTS>` with the number of parts dispatched, then `board end-run`" in FLAT
    assert "## building, when it comes back: review, promote, staging card" in FLAT
    assert "board report <N> <k> ok|failed" in FLAT


def test_one_question_per_card_with_a_recommendation():
    assert "One question per card, never a list." in FLAT
    assert "A question without a recommendation is not allowed." in FLAT


def test_the_owner_s_states_are_his():
    assert "`board set` refuses ready, fix, approved and answered" in FLAT
    assert "approve anything, set ready, fix, approved or answered, or promote to prod" in FLAT


def test_staging_is_the_end_station():
    assert "**Staging is the end station for the factory**" in FLAT
    assert "Staging is the end station for the factory (owner, 2026-12-16)" in FLAT
    assert "never ask him to put work live, never put out a live card" in FLAT
    assert "board card <N> live" not in FLAT
    assert "Go live?" not in FLAT


def test_checks_are_never_claimed():
    assert "a check that did not run is written as not run, never as passed" in FLAT


def test_fixes_without_arguing():
    assert "Never argue that it matched what he said earlier" in FLAT
    assert "do not ask again and do not argue" in FLAT
    assert "learning/definitions.md" in FLAT


def test_cards_only_for_what_he_can_decide_act_on_or_look_at():
    assert "## Cards: only what he can decide, act on or look at" in FLAT
    assert "One card per issue at a time." in FLAT
    assert "The whole card says one thing." in FLAT
    assert "Never copy his text into a card or a comment" in FLAT


def test_owner_facing_language_is_simple_and_never_a_number_dump():
    assert "Use simple English: short sentences and everyday words, no jargon" in FLAT
    assert "Never send a list of issue numbers, states, SHAs or internal IDs as the message" in FLAT
    assert "A status dump such as a list of approved issues is not a card" in FLAT
    assert "never a list of issue numbers" in FLAT


def test_blocked_cards_and_the_phone():
    assert "`board card <N> blocked`" in FLAT
    assert "Project budget used: $25.03 of $25.00." in FLAT
    assert "Never ask the owner to close an issue." in FLAT
    assert "Never ask him to run a command, use ssh, install something, run `setup-project`" in FLAT


def test_milestones_figma_and_red_checks():
    assert "never ask which work belongs to it" in FLAT
    assert "figma png <FILE> <NODE-ID>" in FLAT
    assert "A red check is work for the factory, not a question for the owner" in FLAT


def test_keys_go_to_the_factory_server_collection():
    for name in ("factory-server/litellm-budget", "factory-server/cards-factory-key", "factory-server/figma-<COMPANY>"):
        assert name in FLAT
    assert "factory-server/figma-SEMP" in FLAT


def test_budget_errors_end_the_run():
    assert "ends the run at once: `board end-run`, no retry" in FLAT
