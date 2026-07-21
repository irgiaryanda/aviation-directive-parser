# Aviation Directive Applicability Engine

Extracts structured applicability rules from Airworthiness Directive PDFs and evaluates aircraft against those rules.

## Overview & How to Run

This engine processes aviation PDFs through a three-stage pipeline:

1. **Extractor** - Reads raw text from PDF files using `pdfplumber`
2. **Parser** - Uses a Databyte LLM to extract structured JSON conforming to Pydantic schemas
3. **Evaluator** - Applies deterministic logic to determine AD applicability for aircraft

### Setup Commands

```bash
# Clone the repository
git clone https://github.com/irgiaryanda/aviation-directive-parser.git
cd aviation-directive-parser

# Create and activate virtual environment
py -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure API key
# Edit .env and set: DATABYTE_API_KEY=your_api_key_here

# Run the pipeline
python main.py
```
## Outputs

Running the pipeline automatically generates physical artifacts in the `output/` directory:

- `output/extracted_rules.json` - Raw LLM extraction for auditability
- `output/evaluation_results.csv` - Final compliance matrix with all aircraft evaluations

The pipeline includes automated mathematical validation via 13 strict `assert` statements in `main.py` to verify exact business logic outcomes.
