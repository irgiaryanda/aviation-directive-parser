# Aviation Directive Applicability Engine - Technical Report

## 1. Approach

### Text Extraction

The `extractor.py` module uses `pdfplumber` to extract text from PDF files. This library provides robust handling of multi-page documents and preserves page boundaries, which is important for maintaining document structure during extraction.

### LLM + Pydantic Architecture

The core innovation is the pairing of an LLM with Pydantic for structured output. The `parser.py` module sends extracted text to the Databyte API with a system prompt instructing the model to output only valid JSON. Pydantic's `model_validate_json` then enforces the schema, catching any drift or hallucination.

This approach provides:
- Semantic understanding of aviation terminology (SB numbers, modification codes, model designations)
- Deterministic output validation
- Prevention of schema drift through strict type enforcement

### Evaluation Logic

The `evaluator.py` module implements straightforward boolean logic:
- Model in scope? No → "Not applicable"
- Excluded modification present? Yes → "Not affected"
- Otherwise → "Affected"

The matching uses case-insensitive substring comparison with numeric code extraction for robustness.

## 2. Challenges

Aviation PDFs are inherently messy: inconsistent table formatting, varying terminology across regulatory bodies (EASA vs FAA), and legacy document structures. Writing regex patterns to handle every variation would require hundreds of rules and constant maintenance.

Instead, the LLM handles semantic understanding while Pydantic constrains the output. This hybrid approach captures the flexibility needed for varied document formats while maintaining deterministic validation at the output boundary.

## 3. Limitations

Currently, `main.py` is hardcoded to process the two specific PDFs provided in the `data/` directory. In a production system handling hundreds of ADs, this would be refactored to:

- Directory scanner processing all PDFs in a folder
- Event-driven architecture (e.g., AWS S3 trigger on upload)
- Batch processing with result persistence to a database

Additionally, MSN (Manufacturer Serial Number) constraints are extracted as raw strings. A production system would need additional logic to parse range expressions like "MSN 45000 through 45999".

## 4. Trade-offs: LLM vs VLM vs Regex

### Why not Regex alone?

Regex cannot handle semantic variation. The same modification might appear as "SB A320-57-1089 Rev. 04", "Service Bulletin A320-57-1089 Revision 04", or "SB-A320-57-1089". Writing patterns for each variant is unsustainable at scale.

### Why not VLM (Vision Language Model)?

VLMs process documents as images, which introduces:
- Higher latency (image encoding vs text processing)
- Higher cost (compute-intensive pixel analysis)
- Lower accuracy on structured text (OCR errors in tables)

Since these AD PDFs contain extractable text layers, a standard LLM with robust text extraction is significantly faster, more cost-effective, and easier to benchmark.

### Chosen Architecture

```
PDF → pdfplumber → Raw Text → Databyte LLM → Pydantic ADRule → Evaluator → Applicability Result
```

This pipeline balances accuracy, speed, and maintainability for production deployment.