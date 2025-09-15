**Power BI Client Example**

- Purpose: Example Power Query (M) to call DataStream FYI API from Power BI and paginate results for `/api/journal-details`.
- Location: `docs/guides/sdk/powerbi/JournalDetails.pq`

**What It Does**

- Builds requests to `GET /api/journal-details` with headers `x-api-key` and `x-api-tenantid`.
- Supports query options: `PageSize`, `PageNumber` (auto), `Sort`, `Expression`, `Fields`, `Expand`.
- Follows pagination via `hasNextPage` or `totalPages` fallback.
- Flattens `items` into a table dynamically.

**Setup Steps (Power BI Desktop)**

- Get Data -> Blank Query -> Advanced Editor -> paste contents of `JournalDetails.pq`.
- Replace placeholders for `BaseUrl`, `ApiKey`, and `TenantId`, or create Power BI Parameters and bind them.
- When prompted for credentials, choose `Anonymous` for the `BaseUrl` domain (headers carry auth).
- If needed, set Privacy to `Organizational` or `Public` for the `BaseUrl` domain to avoid folding issues.

**Parameters To Tweak**

- `BaseUrl`: API host, e.g. `https://api.yourcompany.com` or `https://localhost:5001`.
- `ApiKey`: Value for header `x-api-key`.
- `TenantId`: Value for header `x-api-tenantid`.
- `PageSize`: Default `500` (adjust to server limits/performance).
- `Sort`: Example `"glEffectiveDate desc"`.
- `Expression`: Example `"periodYear eq 2025 and periodNumber le 6"`.
- `Fields`: Comma-separated projected fields, e.g. `"environmentId,fullGlAccount,amount,glEffectiveDate"`.
- `Expand`: Optional; included for parity with the API signature.

**Notes**

- Endpoint shape: response contains `items` (list of `JournalDetail` records) and paging fields (e.g., `hasNextPage`, `totalPages`).
- The query uses `RelativePath` in `Web.Contents` to make the test-connection experience smoother.
- If your API also requires `Authorization: Bearer <token>`, you can add the header in the `Headers` record:
  - Example: add `#"Authorization" = "Bearer " & Token`.

**Troubleshooting**

- 401/403: Verify `ApiKey`, `TenantId`, and any additional auth headers; ensure Power BI credential is set to Anonymous for the host.
- SSL errors: For development with self-signed certs, use `http://localhost:5000` or configure trusted certificates for `https://` endpoints.
- No rows: Confirm filters in `Expression` and `Fields`. Try removing optional filters and start with a small `PageSize`.

**Extending**

- Create additional queries by copying `JournalDetails.pq` and changing `RelativePath` and parameters for other endpoints under `docs/guides/sdk/python/data_stream_fyi_api_client/api`.

**.NET Power BI Sample**

- For a programmatic approach using the Power BI REST SDK, see:
  - `docs/guides/sdk/dotnet/PowerBI.BalanceSheet.Sample`
- The sample:
  - Fetches `GET /api/balances` for a selected period
  - Creates a Power BI push dataset named `DataStreamFYI Balance Sheet`
  - Pushes rows to a `Balances` table
  - You can then create a report in Power BI Service on that dataset
