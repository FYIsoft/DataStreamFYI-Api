# Authentication

DataStream FYI uses simple header-based authentication optimized for server-to-server integrations. Every request must include two headers:

| Header | Required | Description |
| ------ | -------- | ----------- |
| `x-api-key` | ✔ | API key issued to your organization. Rotate regularly and treat it like a password. |
| `x-api-tenantid` | ✔ | Tenant identifier that scopes the data exposed to the caller. |

## Obtaining Credentials
1. Request access through FYIsoft support or your account manager.
2. Provide the list of environments (production, sandbox) that require access.
3. FYIsoft issues one or more API keys per environment and associates them with tenant IDs.
4. Store keys in a secure vault (Azure Key Vault, AWS Secrets Manager, etc.). Never hard-code them.

## Making Authenticated Requests
```http
GET /api/balances HTTP/1.1
Host: datastream.fyisoft.com
x-api-key: <YOUR_API_KEY>
x-api-tenantid: <YOUR_TENANT_ID>
Accept: application/json
```

### Using Environment Variables
```bash
export DATASTREAM_API_KEY="..."
export DATASTREAM_TENANT_ID="..."

curl \
  --request GET "https://datastream.fyisoft.com/api/calendar-periods" \
  --header "x-api-key: ${DATASTREAM_API_KEY}" \
  --header "x-api-tenantid: ${DATASTREAM_TENANT_ID}"
```

### Using The Python Sample
```bash
python samples/python-cli/cli.py balances list \
  --base-url https://datastream.fyisoft.com \
  --api-key ${DATASTREAM_API_KEY} \
  --tenant-id ${DATASTREAM_TENANT_ID}
```

## Key Rotation
- Maintain at least two active keys per environment so you can roll without downtime.
- Update your downstream secret stores first, then deploy application changes.
- After verifying the new key in production, revoke the old key through the FYIsoft portal or support channel.

## Multi-Tenant Applications
If you resell or manage multiple FYIsoft tenants:
- Keep a dedicated key per tenant or per managed customer.
- Route each request through a tenant-aware secrets store to prevent cross-tenant leakage.
- Log both your internal correlation ID and the `x-request-id` returned by the API to help FYIsoft support trace issues.

## Rate Limiting & Error Handling
- Expect `429 Too Many Requests` if you exceed rate limits. Implement retry/backoff using a jittered exponential algorithm.
- Authentication failures return `401` or `403`. Do not retry without resolving the root cause.
- Unknown tenant IDs return `404` to avoid leaking other tenants. Double-check your configuration before escalating.

For additional headers (pagination, filtering, etc.) continue with the [querying guide](querying-data.md).
