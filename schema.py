"""Pydantic models for Airworthiness Directive data."""

from pydantic import BaseModel


class ADRule(BaseModel):
    """Schema for extracted AD applicability rules."""

    ad_id: str
    aircraft_models: list[str]
    msn_constraints: list[str]
    excluded_if_modifications: list[str]
    required_modifications: list[str]