"""Main entry point for AD parsing pipeline and evaluation."""

import csv
import json
import os

from extractor import extract_text_from_pdf
from evaluator import evaluate_aircraft
from parser import parse_ad_text


def main():
    os.makedirs("output", exist_ok=True)

    easa_text = extract_text_from_pdf("data/EASA_AD_2025-0254R1_1.pdf")
    faa_text = extract_text_from_pdf("data/EASA_AD_US-2025-23-53_1.pdf")

    easa_rule = parse_ad_text(easa_text)
    faa_rule = parse_ad_text(faa_text)

    with open("output/extracted_rules.json", "w") as f:
        json.dump(
            {
                "easa": easa_rule.model_dump(),
                "faa": faa_rule.model_dump(),
            },
            f,
            indent=2,
        )

    all_aircraft = [
        {"model": "MD-11", "msn": "48123", "mods": []},
        {"model": "MD-11F", "msn": "48400", "mods": []},
        {"model": "DC-10-30F", "msn": "47890", "mods": []},
        {"model": "Boeing 737-800", "msn": "30123", "mods": []},
        {"model": "A320-214", "msn": "5234", "mods": []},
        {"model": "A320-232", "msn": "6789", "mods": ["Airbus mod 24591 embodied in production"]},
        {"model": "A320-214", "msn": "4500", "mods": ["Airbus mod 24591 embodied in production"]},
        {"model": "A320-214", "msn": "4567", "mods": []},
        {"model": "A320-214", "msn": "7456", "mods": ["SB A320-57-1089 at Revision 04 embodied in service"]},
        {"model": "A321-111", "msn": "8123", "mods": []},
        {"model": "A321-112", "msn": "364", "mods": ["Airbus mod 24977 embodied in production"]},
        {"model": "A319-100", "msn": "9234", "mods": []},
        {"model": "MD-10-10F", "msn": "46234", "mods": []},
    ]

    expected_results = {
        ("MD-11", "48123"): ("Not applicable", "Affected"),
        ("MD-11F", "48400"): ("Not applicable", "Affected"),
        ("DC-10-30F", "47890"): ("Not applicable", "Affected"),
        ("Boeing 737-800", "30123"): ("Not applicable", "Not applicable"),
        ("A320-214", "5234"): ("Affected", "Not applicable"),
        ("A320-232", "6789"): ("Not affected", "Not applicable"),
        ("A320-214", "4500"): ("Not affected", "Not applicable"),
        ("A320-214", "4567"): ("Affected", "Not applicable"),
        ("A320-214", "7456"): ("Not affected", "Not applicable"),
        ("A321-111", "8123"): ("Affected", "Not applicable"),
        ("A321-112", "364"): ("Not affected", "Not applicable"),
        ("A319-100", "9234"): ("Not applicable", "Not applicable"),
        ("MD-10-10F", "46234"): ("Not applicable", "Affected"),
    }

    results = []
    for ac in all_aircraft:
        easa_result = evaluate_aircraft(
            ac["model"], ac["msn"], ac["mods"], easa_rule
        )
        faa_result = evaluate_aircraft(ac["model"], ac["msn"], ac["mods"], faa_rule)

        key = (ac["model"], ac["msn"])
        expected_easa, expected_faa = expected_results[key]

        assert (
            easa_result == expected_easa
        ), f"EASA mismatch for {ac['model']} MSN {ac['msn']}: got {easa_result}, expected {expected_easa}"
        assert (
            faa_result == expected_faa
        ), f"FAA mismatch for {ac['model']} MSN {ac['msn']}: got {faa_result}, expected {expected_faa}"

        results.append(
            {
                "Aircraft": ac["model"],
                "MSN": ac["msn"],
                "Mods": "|".join(ac["mods"]) if ac["mods"] else "",
                "EASA_Result": easa_result,
                "FAA_Result": faa_result,
            }
        )

    with open("output/evaluation_results.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["Aircraft", "MSN", "Mods", "EASA_Result", "FAA_Result"]
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"All {len(all_aircraft)} test cases passed.")
    print(f"Extracted rules saved to output/extracted_rules.json")
    print(f"Evaluation results saved to output/evaluation_results.csv")


if __name__ == "__main__":
    main()