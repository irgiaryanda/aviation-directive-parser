"""Main entry point for testing PDF extraction."""

from extractor import extract_text_from_pdf


def main():
    pdf_path = "data/EASA_AD_2025-0254R1_1.pdf"
    text = extract_text_from_pdf(pdf_path)
    print(text[:500])


if __name__ == "__main__":
    main()