"""Pydantic models for Airworthiness Directive data."""

from pydantic import BaseModel


class ApplicabilityGroup(BaseModel):
    models: list[str]
    excluded_if_modifications: list[str]


class ADRule(BaseModel):
    ad_id: str
    msn_constraints: list[str]
    applicability_groups: list[ApplicabilityGroup]
    required_modifications: list[str]