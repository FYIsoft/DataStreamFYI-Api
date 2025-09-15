# DataStream FYI Python CLI

This CLI wraps the DataStream FYI REST API and showcases filtering, paging, and export scenarios for balances and journals.

## Prerequisites
- Python 3.9+
- API base URL, API key, and tenant ID from FYIsoft

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # fill in API_BASE_URL, API_KEY, TENANT_ID
```

## Usage
```bash
python cli.py balances list --page-size 25 --page-number 1
python cli.py journals list --account-key 1000-01-0001 --year 2024 --period 3
```

### Useful Flags
- `--expression` – Server-side filters (e.g., `periodYear eq 2024 and periodNumber eq 3`)
- `--fields` – Projection (e.g., `companyCode,glAccount,amountWithSign`)
- `--sort` / `--order-by` – Sorting instructions
- `--format` – `table`, `json`, or `csv`
- `--all` – Iterate through every available page
- `--sum` – Quick aggregate of `amountWithSign`

## Example Scenarios
```bash
# Top credits for Q1 FY24
python cli.py balances list \
  --expression "companyCode eq '100' and periodYear eq 2024 and periodNumber in (1,2,3) and amountWithSign gt 0" \
  --fields "companyCode,periodNumber,glAccount,amountWithSign" \
  --sort "amountWithSign desc" \
  --page-size 25

# Expense accounts for April FY24
python cli.py balances list \
  --expression "calendarCode eq 'CORP' and periodYear eq 2024 and periodNumber eq 4 and amountWithSign lt 0" \
  --fields "companyCode,glAccount,fullGlAccount,amountWithSign" \
  --sort "amountWithSign asc"

# Full export to JSON
python cli.py balances list \
  --expression "companyCode eq '100' and periodYear eq 2024" \
  --fields "companyCode,calendarCode,periodYear,periodNumber,glAccount,amountWithSign" \
  --page-size 200 \
  --all \
  --format json > balances-2024.json
```

## Troubleshooting
- `401`/`403`: Verify headers (`x-api-key`, `x-api-tenantid`) or try regenerating the key.
- `400`: Check your expression syntax against the [querying guide](../../docs/querying-data.md).
- Networking issues: confirm firewall rules allow outbound HTTPS to `datastream.fyisoft.com`.

## Project Layout
- `cli.py` – Click-based entry point
- `datastream_fyi/` – Lightweight REST client and helper functions
- `.env.example` – Template for local config
- `requirements.txt` – Dependency list

For more samples, return to the [samples index](../../docs/samples.md).
