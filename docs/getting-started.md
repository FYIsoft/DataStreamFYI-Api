# Getting Started

This checklist helps you make your first successful call against the DataStream FYI API in minutes. Follow it end-to-end before you start building production integrations.

## 1. Prerequisites
- FYIsoft subscription with DataStream access enabled.
- API key and tenant identifier issued by FYIsoft (request via your account team if needed).
- Base URL for your tenant. Production tenants use `https://datastream.fyisoft.com/` with tenant-specific paths.
- HTTP client (PowerShell, curl, Postman) or a language runtime (Python, .NET, JavaScript).

## 2. Verify Connectivity
```bash
curl -I https://datastream.fyisoft.com/
```
A `200`/`302` response confirms the edge is reachable from your network. Troubleshoot DNS or firewall issues before proceeding.

## 3. Authenticate And Call The Health Endpoint
Replace placeholders with your values and run:

```bash
curl \
  --request GET "https://datastream.fyisoft.com/api/health" \
  --header "x-api-key: <YOUR_API_KEY>" \
  --header "x-api-tenantid: <YOUR_TENANT_ID>"
```

You should receive a JSON payload indicating the service status. If you receive `401` or `403`, double-check your headers and key validity.

## 4. Explore The Portal
1. Navigate to [https://datastream.fyisoft.com/](https://datastream.fyisoft.com/).
2. Sign in with the same credentials used to obtain the key.
3. Use the **API Reference** tab to inspect endpoints and schemas.
4. Click **Try It** to generate sample requests with your tenant and headers.

## 5. Retrieve Your First Dataset
Below is an example call that pages through balances. Adjust the expression to match the entities you own.

```bash
curl \
  --request GET "https://datastream.fyisoft.com/api/balances" \
  --header "x-api-key: <YOUR_API_KEY>" \
  --header "x-api-tenantid: <YOUR_TENANT_ID>" \
  --header "Accept: application/json" \
  --get \
  --data-urlencode "PageSize=50" \
  --data-urlencode "PageNumber=1" \
  --data-urlencode "Expression=periodYear eq 2024 and periodNumber eq 3"
```

The response body contains `items`, `pageNumber`, `pageCount`, and `totalCount`. Use these fields for deterministic iteration.

## 6. Move To An SDK Or Sample
- Prefer typed clients? Head to the [SDK overview](sdk-overview.md) and follow the language-specific instructions.
- Want something running quickly? Check the [samples index](samples.md) for CLI and web starter apps.

## 7. Production Checklist
- Rotate API keys at least quarterly and update downstream secrets managers.
- Implement retry logic with exponential backoff for `429` and `5xx` responses.
- Capture request IDs (returned via the `x-request-id` header) in your logs for support tracing.
- Respect data residency and privacy policies for any exports you persist.

Continue with the in-depth guides below once you are comfortable making calls:
- [Authentication](authentication.md)
- [Querying Data](querying-data.md)
- [Partner Integration Scenarios](partner-integration.md)
