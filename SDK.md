# DataStream FYI SDK Documentation

## Overview

DataStream FYI provides SDKs and client libraries for seamless API integration across multiple programming languages. This document covers available SDKs, integration patterns, and best practices.

## Available SDKs

### 🐍 Python SDK

#### Installation

The Python client is available as a standalone module that can be integrated into any Python application.

```bash
# Copy the client module to your project
cp docs/guides/apps/python-web/client.py your_project/
# or
cp docs/guides/apps/python-web/datastream_client.py your_project/
```

#### Basic Usage

```python
from client import DataStreamClient

# Initialize the client
client = DataStreamClient(
    base_url='https://your-api-url.com',
    api_key='your-api-key',
    tenant_id='your-tenant-id'
)

# Get companies
companies = client.get_companies()

# Get balances with filtering
params = {
    'Expression': "periodYear eq 2024 and periodNumber eq 3",
    'PageSize': 50,
    'PageNumber': 1,
    'OrderBy': 'amountWithSign desc'
}
balances = client.get_balances(params)

# Get journal details for an account
journals = client.get_journals('1000-01-0001', year='2024', period='3')
```

#### Enhanced Client Features

The `datastream_client.py` provides additional functionality:

```python
from datastream_client import DataStreamClient

client = DataStreamClient(base_url, api_key, tenant_id)

# Automatic pagination
all_balances = client.get_all_balances(filters={
    'periodYear': 2024,
    'segment2': '01'
})

# Batch operations
results = client.batch_get_journals(
    account_keys=['1000-01-0001', '2000-01-0001'],
    year=2024
)

# Error handling with retries
client.set_retry_policy(max_retries=3, backoff_factor=2)
```

#### Client Methods

| Method | Description | Parameters |
|--------|-------------|------------|
| `get_companies()` | Retrieve all companies/environments | None |
| `get_calendar_periods()` | Get calendar period definitions | None |
| `get_reporting_segments()` | Get segment structure | None |
| `get_balances(params)` | Query balance data | Query parameters dict |
| `get_journals(account, year, period)` | Get journal entries | Account key, optional year/period |

### 🔷 .NET SDK (Planned)

```csharp
// Coming soon
using DataStreamFYI.SDK;

var client = new DataStreamClient(new DataStreamOptions
{
    BaseUrl = "https://your-api-url.com",
    ApiKey = "your-api-key",
    TenantId = "your-tenant-id"
});

var balances = await client.GetBalancesAsync(new BalanceQuery
{
    Year = 2024,
    Period = 3,
    PageSize = 50
});
```

### 📦 JavaScript/TypeScript SDK (Planned)

```javascript
// Coming soon
import { DataStreamClient } from '@datastream-fyi/sdk';

const client = new DataStreamClient({
    baseUrl: 'https://your-api-url.com',
    apiKey: 'your-api-key',
    tenantId: 'your-tenant-id'
});

const balances = await client.getBalances({
    year: 2024,
    period: 3,
    pageSize: 50
});
```

## API Integration Patterns

### Authentication

All API requests require authentication headers:

```http
x-api-key: your-api-key
x-api-tenantid: your-tenant-id
Accept: application/json
```

### Query Syntax

DataStream FYI uses OData-style query expressions:

```
Expression: "fieldName eq 'value' and numericField gt 100"
OrderBy: "fieldName desc"
PageSize: 50
PageNumber: 1
```

### Pagination

All list endpoints support pagination:

```python
params = {
    'PageSize': 50,      # Records per page (max 1000)
    'PageNumber': 1,     # Current page (1-based)
}
response = client.get_balances(params)

# Response includes:
# - items: Array of records
# - totalCount: Total number of records
# - pageNumber: Current page
# - pageSize: Records per page
```

### Filtering

Use the Expression parameter for complex filtering:

```python
# Simple equality
"environmentId eq 'PROD'"

# Multiple conditions
"periodYear eq 2024 and periodNumber eq 3"

# Range queries
"amountWithSign gt 1000 and amountWithSign lt 10000"

# String operations
"startswith(fullGlAccount, '1000')"

# Combination
"periodYear eq 2024 and segment2 eq '01' and amountWithSign ne 0"
```

### Sorting

```python
# Single field
"OrderBy": "amountWithSign desc"

# Multiple fields
"OrderBy": "periodYear desc, periodNumber desc"
```

## Best Practices

### 1. Error Handling

Always implement proper error handling:

```python
try:
    response = client.get_balances(params)
except requests.HTTPError as e:
    if e.response.status_code == 401:
        print("Authentication failed - check API key")
    elif e.response.status_code == 429:
        print("Rate limit exceeded - implement backoff")
    else:
        print(f"API error: {e}")
```

### 2. Rate Limiting

Implement exponential backoff for rate limits:

```python
import time
import random

def retry_with_backoff(func, max_retries=3):
    for attempt in range(max_retries):
        try:
            return func()
        except requests.HTTPError as e:
            if e.response.status_code == 429 and attempt < max_retries - 1:
                wait_time = (2 ** attempt) + random.uniform(0, 1)
                time.sleep(wait_time)
            else:
                raise
```

### 3. Efficient Pagination

For large datasets, process pages incrementally:

```python
def process_all_balances(client, filters):
    page = 1
    page_size = 100

    while True:
        params = {
            'Expression': filters,
            'PageSize': page_size,
            'PageNumber': page
        }

        response = client.get_balances(params)
        items = response.get('items', [])

        # Process current page
        for item in items:
            process_balance(item)

        # Check if more pages exist
        total_count = response.get('totalCount', 0)
        if page * page_size >= total_count:
            break

        page += 1
```

### 4. Caching

Implement caching for reference data:

```python
from functools import lru_cache
from datetime import datetime, timedelta

class CachedDataStreamClient(DataStreamClient):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._cache_timestamp = {}
        self._cache_data = {}
        self._cache_ttl = timedelta(minutes=15)

    def get_companies(self):
        cache_key = 'companies'
        if self._is_cache_valid(cache_key):
            return self._cache_data[cache_key]

        data = super().get_companies()
        self._update_cache(cache_key, data)
        return data

    def _is_cache_valid(self, key):
        if key not in self._cache_timestamp:
            return False
        return datetime.now() - self._cache_timestamp[key] < self._cache_ttl

    def _update_cache(self, key, data):
        self._cache_timestamp[key] = datetime.now()
        self._cache_data[key] = data
```

### 5. Connection Pooling

For high-volume applications:

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_session():
    session = requests.Session()

    # Configure retry strategy
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504]
    )

    # Configure connection pooling
    adapter = HTTPAdapter(
        max_retries=retry_strategy,
        pool_connections=10,
        pool_maxsize=10
    )

    session.mount("http://", adapter)
    session.mount("https://", adapter)

    return session
```

## Common Use Cases

### 1. Financial Reporting Dashboard

```python
def get_dashboard_data(client, year, period):
    # Get balance summary
    balance_params = {
        'Expression': f"periodYear eq {year} and periodNumber eq {period}",
        'PageSize': 100,
        'OrderBy': 'amountWithSign desc'
    }
    balances = client.get_balances(balance_params)

    # Calculate totals by account type
    totals = {}
    for balance in balances.get('items', []):
        account_type = balance['fullGlAccount'][:1]  # First digit
        if account_type not in totals:
            totals[account_type] = 0
        totals[account_type] += balance.get('amountWithSign', 0)

    return {
        'balances': balances,
        'totals': totals,
        'period': f"{year}-{period:02d}"
    }
```

### 2. Account Reconciliation

```python
def reconcile_account(client, account_key, year, period):
    # Get account balance
    balance_params = {
        'Expression': f"fullGlAccount eq '{account_key}' and periodYear eq {year} and periodNumber eq {period}",
        'PageSize': 1
    }
    balance_response = client.get_balances(balance_params)

    # Get journal entries
    journals_response = client.get_journals(account_key, year, period)

    # Calculate journal total
    journal_total = sum(
        j.get('amount', 0) for j in journals_response.get('items', [])
    )

    # Compare
    balance = balance_response.get('items', [{}])[0].get('amountWithSign', 0)

    return {
        'account': account_key,
        'balance': balance,
        'journal_total': journal_total,
        'difference': balance - journal_total,
        'reconciled': abs(balance - journal_total) < 0.01
    }
```

### 3. Multi-Entity Consolidation

```python
def consolidate_entities(client, year, period, entities):
    consolidated = {}

    for entity in entities:
        params = {
            'Expression': f"segment2 eq '{entity}' and periodYear eq {year} and periodNumber eq {period}",
            'PageSize': 1000
        }

        response = client.get_balances(params)

        for balance in response.get('items', []):
            account = balance.get('glAccount')
            amount = balance.get('amountWithSign', 0)

            if account not in consolidated:
                consolidated[account] = {
                    'total': 0,
                    'entities': {}
                }

            consolidated[account]['total'] += amount
            consolidated[account]['entities'][entity] = amount

    return consolidated
```

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| 401 Unauthorized | Verify API key and tenant ID |
| 404 Not Found | Check API endpoint URL and resource path |
| 429 Too Many Requests | Implement rate limiting and backoff |
| 500 Server Error | Contact support, check API status |
| SSL Certificate Error | For local dev, set `verify=False` (not for production) |
| Timeout Errors | Increase timeout, implement retry logic |

### Debug Mode

Enable debug logging:

```python
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger('datastream_client')

class DebugDataStreamClient(DataStreamClient):
    def get(self, endpoint, params=None):
        logger.debug(f"GET {endpoint} with params: {params}")
        response = super().get(endpoint, params)
        logger.debug(f"Response: {response}")
        return response
```

## Support & Resources

- **API Documentation**: Access Swagger UI at `https://your-api-url/swagger`
- **Sample Application**: See `/docs/guides/apps/python-web/` for complete example
- **GitHub Repository**: [DataStreamFYI on GitHub](https://github.com/fyisoft/DataStreamFYI)

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2024-01 | Initial Python SDK release |
| 1.1.0 | TBD | .NET SDK planned |
| 1.2.0 | TBD | JavaScript/TypeScript SDK planned |

---

*For API-specific documentation, refer to the [API Documentation](../README.md#api-documentation) section in the main README.*