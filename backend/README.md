# Lexical Analyzer DFA — Backend

Flask REST API for a DFA-inspired lexical analyzer.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

API: `POST /api/analyze` with JSON `{ "code": "int x = 10;" }`.
