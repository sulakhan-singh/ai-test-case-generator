# AI Test Case Generator

Generate reviewable test scenarios and export JSON, CSV and Pytest templates.

An independent quality engineering portfolio demonstration.

## Requirements

Python 3.11 or newer.

## Setup

Create and activate a virtual environment, then install dependencies.

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux
# source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

```bash
python generator.py "Quantity must be between 0 and 100"
python -m pytest
```

## Project files

- `generator.py`
- `llm.py`
- `requirements.txt`
- `test_generator.py`

## Notes

Optional model integration uses `OPENAI_API_KEY` and `OPENAI_MODEL` environment variables. Local mode works without them.
