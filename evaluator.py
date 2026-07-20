"""Applicability evaluation logic for AD rules."""

import re
from schema import ADRule


def evaluate_aircraft(
    aircraft_model: str, msn: str, modifications: list[str], ad_rule: ADRule
) -> str:
    """Evaluate if an aircraft is affected by an AD rule.

    Returns:
        "Not applicable" - model not in AD scope
        "Not affected"   - model in scope but excluded by modification
        "Affected"       - model in scope with no excluding modifications
    """
    if aircraft_model not in ad_rule.aircraft_models:
        return "Not applicable"

    for mod in modifications:
        mod_lower = mod.lower()
        for excluded in ad_rule.excluded_if_modifications:
            excluded_lower = excluded.lower()
            if mod_lower in excluded_lower or excluded_lower in mod_lower:
                return "Not affected"
            if _mod_code_matches(mod_lower, excluded_lower):
                return "Not affected"

    return "Affected"


def _mod_code_matches(mod_text: str, excluded_text: str) -> bool:
    """Check if modification codes match between mod and excluded text."""
    mod_codes = re.findall(r"\d+", mod_text)
    for code in mod_codes:
        if len(code) >= 4 and code in excluded_text:
            return True
    return False
