Java Simple Client (no dependencies)

- Location: `docs/guides/sdk/java`
- Purpose: Minimal Java 11+ example that calls the DataStream FYI API with required headers and prints JSON.

Prerequisites

- Java 11+ (uses built-in `java.net.http.HttpClient`)
- Reachable DataStream FYI API, API key, and tenant id

Run (compile + execute)

- Set env vars (or pass as args):
  - `DATASTREAMFYI_BASE_URL` (e.g., `https://localhost:5001`)
  - `DATASTREAMFYI_API_KEY`
  - `DATASTREAMFYI_TENANT_ID`
- Compile and run (Balances):
  - `cd docs/guides/sdk/java`
  - `javac SimpleClient.java`
  - `java SimpleClient balances "periodYear eq 2025 and periodNumber eq 6" 500`
- Reporting Segments example:
  - `java SimpleClient reporting-segments "segmentType eq 'Department'" 500`

What it does

- Calls either `GET /api/balances` or `GET /api/reporting-segments`
- Handles paging: increments `PageNumber` until `hasNextPage` is false (basic detection)
- Adds headers `x-api-key` and `x-api-tenantid`
- Prints HTTP status and raw JSON response to stdout

Notes

- To fetch other endpoints, change the path from `/api/balances` to your target (e.g., `/api/journal-details`).
- This sample avoids external dependencies; it prints raw JSON rather than mapping types.
