from src.fact_checker import validate_numbers_used
from src.feedback_loop import calibration_error


def test_scenario_difference_preserves_direction_and_magnitude():
    result = calibration_error(90, 100)
    assert result["signed_difference"] == -10
    assert result["absolute_error"] == 10
    assert result["percent_error"] == -0.1


def test_narrative_amounts_must_match_their_own_scenario():
    metrics = {"original_estimated_cost": 100, "savings_range": {"low": 10, "base": 20, "high": 30}}
    payload = {"headline_metrics": metrics}
    fields = {"original_estimated_cost": 100, "savings_low": 10, "savings_base": 20, "savings_high": 30}
    response = {"executive_summary": {"numbers_used": fields}}
    assert validate_numbers_used(response, payload)[0]
    fields.update(savings_low=30, savings_high=10)
    assert not validate_numbers_used(response, payload)[0]
    del fields["savings_low"]
    assert not validate_numbers_used(response, payload)[0]
