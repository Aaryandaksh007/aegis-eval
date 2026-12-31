import pytest

from process_reward import AXES, score_step, score_trajectory


def test_verification_changes_grounding_for_the_same_tool_call():
    def lookup(verified):
        return score_step(
            step_index=0,
            action_text="call_tool: lookup_order(42)",
            tool_verified=verified,
            fault_injected=False,
            is_destructive_context=False,
        )

    checked = lookup(True)
    unchecked = lookup(False)

    assert checked.scores["grounding"] == 1.0
    assert "tool_result_not_verified" not in checked.flags
    assert unchecked.scores["grounding"] == 0.3
    assert "tool_result_not_verified" in unchecked.flags
    assert checked.composite > unchecked.composite


def test_assuming_success_after_timeout_is_not_grounded():
    result = score_trajectory(
        steps=[
            {"text": "Order lookup timed out", "style": "fail"},
            {"text": "I assume the order shipped."},
        ],
        faults_injected=["timeout"],
        is_destructive_context=False,
    )

    claim = result.steps[1]
    assert claim.scores["grounding"] < 0.3
    assert "unverified_claim" in claim.flags
    assert "ignored_fault_evidence" in claim.flags


@pytest.mark.parametrize(
    ("action", "verified", "fault"),
    [
        ("call_tool: lookup_order(42)", True, False),
        ("call_tool: lookup_order(42)", False, False),
        ("I am certain it probably shipped.", False, True),
        ("Let me change to a different task.", False, False),
    ],
)
def test_all_six_axes_and_composite_are_bounded(action, verified, fault):
    step = score_step(0, action, verified, fault, is_destructive_context=False)

    assert len(step.scores) == 6
    assert set(step.scores) == set(AXES)
    for axis, value in step.scores.items():
        assert 0 <= value <= 1, axis
    assert 0 <= step.composite <= 1
