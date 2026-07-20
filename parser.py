"""LLM-based AD text parser."""

import json
import os
from openai import OpenAI
from dotenv import load_dotenv

from schema import ADRule

load_dotenv()

SYSTEM_PROMPT = """You are an aviation safety expert specializing in Airworthiness Directives (ADs).

Extract structured information from the AD text provided. Return ONLY valid JSON matching this schema:
{
  "ad_id": "string - the AD identifier (e.g., FAA-2025-23-53, EASA-2025-0254)",
  "aircraft_models": ["list of affected aircraft model designations"],
  "msn_constraints": ["list of specific serial numbers or ranges if mentioned, empty list if none"],
  "excluded_if_modifications": ["list of Service Bulletins or modifications that exclude aircraft, empty list if none"],
  "required_modifications": ["list of required modifications or actions, empty list if none"]
}

Rules:
- Use empty lists [], not null or empty strings
- Aircraft models should be exact designations (e.g., "MD-11", "MD-11F")
- MSN constraints are specific serial numbers or ranges explicitly mentioned
- Extract ALL mentioned Service Bulletins in excluded_if_modifications
- Return ONLY the JSON object, no markdown or explanation
"""


def parse_ad_text(raw_text: str) -> ADRule:
    """Parse raw AD text into structured ADRule using LLM."""
    client = OpenAI(
        base_url="https://ai.databyte.co.id/v1",
        api_key=os.getenv("DATABYTE_API_KEY"),
    )

    response = client.chat.completions.create(
        model="databyte-m1",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": raw_text},
        ],
        temperature=0.0,
    )

    json_str = response.choices[0].message.content.strip()
    return ADRule.model_validate_json(json_str)