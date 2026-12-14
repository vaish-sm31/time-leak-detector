from __future__ import annotations

from typing import Any, Dict, List, Tuple


def validate_numbers_used(llm_output, payload, tolerance=1e-6):
    """Check required financial fields against their corresponding scenario values."""
    summary = llm_output.get("executive_summary") if isinstance(llm_output, dict) else None
    values = summary.get("numbers_used") if isinstance(summary, dict) else None
    if not isinstance(values, dict):
        return False, ["Missing numbers_used object."]
    metrics = payload["headline_metrics"]
    expected = {"original_estimated_cost": metrics["original_estimated_cost"]}
    expected.update({f"savings_{k}": v for k, v in metrics["savings_range"].items()})
    if values.keys() != expected.keys():
        return False, ["Expected the baseline and low, base and high scenario fields."]
    errors = []
    for name, target in expected.items():
        value = values[name]
        if type(value) not in (int, float) or not abs(value - target) <= tolerance:
            errors.append(f"{name} differs from the supplied scenario.")
    return not errors, errors


def strip_numbers_used(llm_output: Dict[str, Any]) -> Dict[str, Any]:
    """
    Removes numbers_used entirely (fallback) if validation fails.
    """
    out = dict(llm_output)
    if "executive_summary" in out and isinstance(out["executive_summary"], dict):
        out["executive_summary"] = dict(out["executive_summary"])
        out["executive_summary"].pop("numbers_used", None)
    return out
