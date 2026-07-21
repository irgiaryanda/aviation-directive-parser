"""Applicability evaluation logic for AD rules."""

import re
from schema import ADRule


def _model_matches(aircraft_model: str, group_models: list[str]) -> bool:
    for model in group_models:
        if aircraft_model in model or model in aircraft_model:
            return True
    return False


def evaluate_aircraft(
    aircraft_model: str, msn: str, modifications: list[str], ad_rule: ADRule
) -> str:
    for group in ad_rule.applicability_groups:
        if _model_matches(aircraft_model, group.models):
            for mod in modifications:
                mod_lower = mod.lower()
                for excluded in group.excluded_if_modifications:
                    excluded_lower = excluded.lower()
                    if mod_lower in excluded_lower or excluded_lower in mod_lower:
                        return "Not affected"
                    if _mod_code_matches(mod_lower, excluded_lower):
                        return "Not affected"
            return "Affected"
    return "Not applicable"


def _mod_code_matches(mod_text: str, excluded_text: str) -> bool:
    mod_codes = re.findall(r"\d+", mod_text)
    for code in mod_codes:
        if len(code) >= 4 and code in excluded_text:
            return True
    return False