# Querying Data

Core endpoints such as balances, journals, and reporting segments expose a consistent query surface. Understanding the contract helps you build predictable and performant data pipelines.

## Request Parameters
| Parameter | Required | Description |
| --------- | -------- | ----------- |
| `PageSize` | ✔ | Number of items per page. Max depends on endpoint (commonly 200). |
| `PageNumber` | ✔ | 1-based index of the page to return. |
| `Expression` | ✖ | Filter logic using the FYIsoft expression syntax (similar to OData). |
| `OrderBy` / `Sort` | ✖ | Comma-separated list of fields with optional `asc`/`desc`. |
| `Fields` | ✖ | Comma-separated projection of fields to include in the response. |
| `Expand` | ✖ | Include related entities when supported (see API portal for details). |

## Pagination Patterns
```python
import requests

BASE_URL = "https://datastream.fyisoft.com"
HEADERS = {
    "x-api-key": "<API_KEY>",
    "x-api-tenantid": "<TENANT_ID>"
}

page_number = 1
items = []

while True:
    params = {
        "PageSize": 200,
        "PageNumber": page_number,
        "Expression": "periodYear eq 2024"
    }
    response = requests.get(f"{BASE_URL}/api/balances", headers=HEADERS, params=params, timeout=30)
    response.raise_for_status()
    payload = response.json()

    items.extend(payload.get("items", []))
    if page_number >= payload.get("pageCount", 0):
        break

    page_number += 1
```

- Persist the `pageNumber`, `pageCount`, and `totalCount` fields for observability.
- Use incremental pulls by filtering on `modifiedOn` or `periodYear` where available.

## Expression Syntax Tips
The expression language matches what you see in the portal. Common operators:
- Equality / inequality: `companyCode eq '100'`, `amountWithSign ne 0`
- Comparison: `periodYear ge 2023`, `amountWithSign gt 0`
- Set membership: `segment2 in ('US', 'CA')`
- Pattern matching: `glAccount like '4%'`
- Logical grouping: `(... and ...) or (...)`

Always validate expressions in the portal before embedding them in automations.

## Field Projection
Reducing payload size improves performance:
```bash
curl ... --data-urlencode "Fields=companyCode,glAccount,amountWithSign"
```

## Sorting
Specify deterministic ordering when iterating through pages to avoid duplicates or skips after data changes:
```bash
curl ... --data-urlencode "OrderBy=periodYear desc, periodNumber desc, glAccount asc"
```

## Error Recovery
- `400 Bad Request`: Expression syntax or parameter validation failed. Inspect the response body for the offending field.
- `404 Not Found`: Tenant or resource does not exist. Confirm IDs.
- `500`/`503`: Retry with backoff. Capture `x-request-id` and escalate if persistent.

Continue with the [data domain overview](data-products.md) to understand the objects returned by these queries.
