DataStream FYI - Python App (Balances)

This small Python app queries the DataStream FYI API for balances and supports server-side filtering, sorting, paging, and field selection as defined by the swagger.json.

Key API details (from swagger):
- Endpoint: GET /api/balances
- Required query params: PageSize, PageNumber
- Optional query params: Sort, Expression, Fields, Expand
- Auth headers: x-api-key, x-api-tenantid

Security notes
- Never commit real secrets. Use .env only locally. The provided .env.example is a template.
- Headers with secrets are loaded from environment variables at runtime.

Quick start (Windows PowerShell)
1) Create and activate a venv
   python -m venv .venv
   . .\.venv\Scripts\Activate.ps1

2) Install dependencies
   python -m pip install -r requirements.txt

3) Configure environment
   - Copy .env.example to .env and fill the values
       API_BASE_URL, API_KEY, TENANT_ID
   - Or set environment variables directly

4) Run the CLI (examples below)
   python cli.py --base-url %API_BASE_URL% --api-key {{API_KEY}} --tenant-id {{TENANT_ID}} balances list --page-size 25 --page-number 1 --format table

Note: Replace {{API_KEY}} and {{TENANT_ID}} with your environment variables or pass values via a .env file. Do not paste secrets directly into commands.

Financially appropriate examples
Below are examples tailored to common finance analysis scenarios. The Expression syntax is implemented server-side (IQueryStore). Adjust to match your environment's supported operators and field names (from the Balance schema: companyCode, calendarCode, periodYear, periodNumber, glAccount, fullGlAccount, amountWithSign, currencyCode, etc.).

1) Top credits (positive amounts) for a company and quarter
   python cli.py balances list \
     --page-size 10 \
     --page-number 1 \
     --sort "amountWithSign desc, glAccount asc" \
     --fields "companyCode,calendarCode,periodYear,periodNumber,glAccount,amountWithSign,currencyCode" \
     --expression "companyCode == '100' and periodYear == 2024 and periodNumber in (1,2,3) and amountWithSign > 0" \
     --format table --sum

2) Expense accounts (negative amounts) for a given month
   python cli.py balances list \
     --page-size 50 \
     --page-number 1 \
     --sort "amountWithSign asc" \
     --fields "companyCode,calendarCode,periodYear,periodNumber,glAccount,fullGlAccount,amountWithSign" \
     --expression "companyCode == '200' and calendarCode == 'CORP' and periodYear == 2024 and periodNumber == 4 and amountWithSign < 0" \
     --format table --sum

3) Filter by GL segment and show base fields
   python cli.py balances list \
     --page-size 25 \
     --page-number 1 \
     --fields "companyCode,glAccount,fullGlAccount,amountWithSign" \
     --expression "glAccount like '4%' and amountWithSign <> 0" \
     --format table

4) Retrieve full dataset across all pages (be mindful of volume)
   python cli.py balances list \
     --page-size 200 \
     --all \
     --fields "companyCode,calendarCode,periodYear,periodNumber,glAccount,amountWithSign" \
     --expression "companyCode == '100' and periodYear == 2024" \
     --format json > balances-2024.json

CLI usage
- Table output columns can be customized:
   python cli.py balances list --columns "companyCode,glAccount,amountWithSign" --page-size 25 --page-number 1
- Compute a quick sum over amountWithSign of the shown rows with --sum.
- Use --format json to get the raw API shape including paging metadata.

Troubleshooting
- 401/403/400 errors: Check API_BASE_URL, headers (API_KEY, TENANT_ID), and Expression syntax.
- Required params: The API requires PageSize and PageNumber. Defaults are provided by the CLI, but you can override them.
- Certificates / proxies: If you need custom TLS or proxies, set REQUESTS_CA_BUNDLE, HTTP(S)_PROXY env vars as appropriate.

Project layout
- cli.py: Command-line entry point
- datastream_fyi/
  - client.py: Minimal HTTP client with auth and pagination
  - balances.py: Balances helper wrappers
- requirements.txt: Dependencies
- .env.example: Template for local config
- README.md: This guide
