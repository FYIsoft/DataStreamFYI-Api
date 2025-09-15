# SDK Overview

Language-specific SDKs and connectors live under [`sdks/`](../sdks/). Each folder contains source code, build instructions, and usage guides. This document summarizes their maturity and entry points.

| Language / Tool | Folder | Status | Highlights |
| --------------- | ------ | ------ | ---------- |
| Python | [`sdks/python`](../sdks/python) | Stable | Auto-generated client with sync/async support, compatible with Python 3.9+. Published through `pyproject.toml`. |
| .NET | [`sdks/csharp`](../sdks/csharp) | In development | Working solution file and sample project scaffold. Targeting .NET 8. |
| Power BI | [`sdks/powerbi`](../sdks/powerbi) | Beta | Custom connector `.pq` file for direct-mode reports. |
| JavaScript / TypeScript | [`sdks/javascript`](../sdks/javascript) | Planned | TypeScript client skeleton with package metadata. |
| Java | [`sdks/java`](../sdks/java) | Planned | Simple blocking client for quick proofs-of-concept. |
| .NET BI Sample | [`sdks/dotnet`](../sdks/dotnet) | Sample | Power BI balance sheet sample solution. |

## Working With The Python Client
```bash
cd sdks/python
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

```python
from data_stream_fyi_api_client.api.balances import get_balances
from data_stream_fyi_api_client.client import AuthenticatedClient

client = AuthenticatedClient(
    base_url="https://datastream.fyisoft.com",
    token="<API_KEY>",
    tenant="<TENANT_ID>"
)
response = get_balances.sync_detailed(
    client=client,
    page_size=100,
    page_number=1
)
print(response.parsed.items)
```

Refer to the README in each SDK folder for language-specific patterns and build commands. Contributions and bug reports are welcome—submit issues with reproduction steps and environment details.
