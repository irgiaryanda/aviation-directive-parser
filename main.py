"""Main entry point for AD parsing pipeline."""

from extractor import extract_text_from_pdf
from parser import parse_ad_text


def main():
    pdf_path = "data/EASA_AD_2025-0254R1_1.pdf"
    raw_text = extract_text_from_pdf(pdf_path)
    ad_rule = parse_ad_text(raw_text)
    print(ad_rule.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
