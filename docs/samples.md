# Sample Applications

Ready-to-run examples live under [`samples/`](../samples/). They demonstrate authenticated requests, paging, and common analysis workflows. Use them as-is for quick wins or as templates for your solutions.

## Python CLI (`samples/python-cli`)
- Command-line tool that wraps balances and journal endpoints.
- Supports expressions, field projection, and CSV/JSON/table exports.
- Ideal for data engineers who want to script extracts or debug filters.
- See the included README for virtual environment setup and command examples.

## Python Web (`samples/python-web`)
- Flask-based web dashboard that surfaces balances and journals.
- Includes client abstraction, UI smoke tests, and `.env` templates.
- Demonstrates how to build interactive experiences on top of the API.

## Running Locally
```bash
# Python CLI
cd samples/python-cli
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python cli.py balances list --page-size 25 --page-number 1

# Python Web
cd ../python-web
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug
```

Be sure to copy `.env.example` files to `.env` and supply your API key and tenant before running. Never commit real secrets.

If you build additional samples (PowerShell scripts, BI dashboards, etc.) place them under `samples/<technology>` with a README and link back to this index.
