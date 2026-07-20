"""Main entry point for AD parsing pipeline and evaluation."""

from extractor import extract_text_from_pdf
from parser import parse_ad_text
from evaluator import evaluate_aircraft


def main():
    easa_pdf = "data/EASA_AD_2025-0254R1_1.pdf"
    faa_pdf = "data/EASA_AD_US-2025-23-53_1.pdf"

    easa_text = extract_text_from_pdf(easa_pdf)
    faa_text = extract_text_from_pdf(faa_pdf)

    easa_rule = parse_ad_text(easa_text)
    faa_rule = parse_ad_text(faa_text)

    test_aircraft = [
        {"model": "MD-11F", "msn": "48400", "mods": []},
        {"model": "A320-214", "msn": "4500", "mods": ["mod 24591 (production)"]},
        {"model": "A320-214", "msn": "4500", "mods": []},
    ]

    print("=" * 60)
    print("AD APPLICABILITY EVALUATION RESULTS")
    print("=" * 60)

    for i, ac in enumerate(test_aircraft, 1):
        easa_result = evaluate_aircraft(ac["model"], ac["msn"], ac["mods"], easa_rule)
        faa_result = evaluate_aircraft(ac["model"], ac["msn"], ac["mods"], faa_rule)

        print(f"\nTest {i}: {ac['model']} | MSN: {ac['msn']} | Mods: {ac['mods']}")
        print(f"  EASA AD {easa_rule.ad_id}: {easa_result}")
        print(f"  FAA AD {faa_rule.ad_id}: {faa_result}")


if __name__ == "__main__":
    main()