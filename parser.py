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
  "ad_id": "string - the AD identifier",
  "msn_constraints": ["list of serial number ranges if mentioned, empty list if none"],
  "applicability_groups": [
    {
      "models": ["list of aircraft model designations in this group"],
      "excluded_if_modifications": ["ONLY include SBs or mods that explicitly make aircraft NOT APPLICABLE or EXCEPTED for this group"]
    }
  ],
  "required_modifications": ["list of required modifications or actions"]
}

Rules:
- Group aircraft models by their applicable exclusion rules
- Only extract to excluded_if_modifications if text contains explicit "except for" or "not applicable" language
- Do NOT include production-built modifications as exclusions - only post-production modifications (SBs, service embodied mods)
- The phrase "mod X embodied in production" is NOT an exclusion - it describes a baseline configuration
- Required actions (SBs required to comply) are NOT exclusions - put them in required_modifications
- Use empty lists [], not null
- Return ONLY the JSON object, no markdown or explanation
"""


def _coerce_to_strings(data):
    if isinstance(data, dict):
        return {k: _coerce_to_strings(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [_coerce_to_strings(item) for item in data]
    elif isinstance(data, (int, float)):
        return str(data)
    return data


def parse_ad_text(raw_text: str) -> ADRule:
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
    parsed = json.loads(json_str)
    parsed = _coerce_to_strings(parsed)
    return ADRule.model_validate(parsed)