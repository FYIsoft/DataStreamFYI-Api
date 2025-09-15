Power BI Balance Sheet (.NET) Sample

- Purpose: Fetch balances from DataStream FYI API and create a Power BI push dataset using Microsoft.PowerBI.Api.
- Location: `docs/guides/sdk/dotnet/PowerBI.BalanceSheet.Sample`

Prerequisites

- Power BI setup (service principal):
  - In Power BI Admin Portal, enable "Allow service principals to use Power BI APIs".
  - Optionally restrict to a security group, and add your app to that group.
  - In the target workspace (New Experience), add the service principal (app) with Contributor role.
- Azure AD app registration:
  - Create a new App Registration (single-tenant is fine), note Application (client) ID and Directory (tenant) ID.
  - Create a Client Secret and note its Value.
  - No additional API permissions are required for Power BI; app-only access is granted via the Power BI Admin setting above.
- The DataStream FYI API accessible and an API key and tenant id.
- .NET 8/9 SDK installed.

Setup

- Set environment variables:
  - `DATASTREAMFYI_BASE_URL` (e.g., `https://localhost:5001` or your API host)
  - `DATASTREAMFYI_API_KEY` (header `x-api-key`)
  - `DATASTREAMFYI_TENANT_ID` (header `x-api-tenantid`)
  - `PBI_TENANT_ID` (Azure AD tenant GUID)
  - `PBI_CLIENT_ID` (App registration / service principal client ID)
  - `PBI_CLIENT_SECRET` (App registration client secret)
  - `PBI_WORKSPACE_ID` (Power BI workspace GUID)
  - Optional: `BALANCE_PERIOD_YEAR` and `BALANCE_PERIOD_NUMBER` (falls back to latest period via `/api/calendar-periods`)

Run

- Restore/build:
  - `dotnet build docs/guides/sdk/dotnet/PowerBI.BalanceSheet.Sample -c Release`
- Execute:
  - `dotnet run --project docs/guides/sdk/dotnet/PowerBI.BalanceSheet.Sample`

What it does

- Calls `GET /api/calendar-periods` to find the latest period (or uses env overrides).
- Pages through `GET /api/balances` for that period and collects rows.
- Creates a push dataset named `DataStreamFYI Balance Sheet` with a `Balances` table:
  - Columns: `fullGlAccount (string)`, `accountCategory (string)`, `companyCode (string)`, `periodYear (Int64)`, `periodNumber (Int64)`, `amountWithSign (Double)`
- Clears existing rows and pushes the current batch.
 - Creates a blank Power BI report bound to that dataset and prints the web URL.

Next steps (reporting)

- Open the printed `webUrl` to the report in Power BI Service and add visuals:
  - Example visual: clustered column chart with `Axis = accountCategory`, `Values = sum(amountWithSign)`, slicer for `periodYear`/`periodNumber`.

Notes

- API auth: Uses headers `x-api-key` and `x-api-tenantid` as defined by the Swagger (`src/Fyi.DataStream.Api/wwwroot/swagger.json`).
- Power BI auth: Acquires an app-only token for scope `https://analysis.windows.net/powerbi/api/.default` with `Microsoft.Identity.Client`.
- Limits: Push datasets have row limits and throttling. Rows are sent in batches of 10k.
 - Creating visuals via API: The REST API creates a blank report bound to your dataset. Visual authoring is done in the Service or via PBIX template import.
