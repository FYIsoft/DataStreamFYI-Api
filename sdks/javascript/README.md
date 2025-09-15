# DataStream FYI JavaScript/TypeScript Client SDK

A simple JavaScript/TypeScript client library for accessing the DataStream FYI API.

## Installation

### Using npm
```bash
npm install datastream-fyi-client
```

### Using yarn
```bash
yarn add datastream-fyi-client
```

### Manual Installation
Copy the `src/` folder to your project and install axios:
```bash
npm install axios
```

## Quick Start

### JavaScript (CommonJS)
```javascript
const { DataStreamService } = require('datastream-fyi-client');

// Initialize the service
const service = new DataStreamService({
  baseUrl: 'https://api.datastream.fyi',
  apiKey: 'your-api-key',
  tenantId: 'your-tenant-id'
});

// Get calendar periods
async function getCalendarPeriods() {
  try {
    const periods = await service.getCalendarPeriods({
      Expression: 'PeriodYear eq 2024',
      Sort: 'PeriodNumber asc',
      PageSize: 50
    });

    console.log(`Found ${periods.TotalCount} periods`);
    periods.Items.forEach(period => {
      console.log(`${period.PeriodDescription}: ${period.PeriodStartDate}`);
    });
  } catch (error) {
    console.error('Error:', error.message);
  }
}

getCalendarPeriods();
```

### JavaScript (ES Modules)
```javascript
import { DataStreamService } from 'datastream-fyi-client';

const service = new DataStreamService({
  baseUrl: 'https://api.datastream.fyi',
  apiKey: 'your-api-key',
  tenantId: 'your-tenant-id'
});

const periods = await service.getCalendarPeriods({
  Expression: 'PeriodYear eq 2024',
  Sort: 'PeriodNumber asc'
});
```

### TypeScript
```typescript
import { DataStreamService, QueryOptions, PagedResult, CalendarPeriod } from 'datastream-fyi-client';

const service = new DataStreamService({
  baseUrl: 'https://api.datastream.fyi',
  apiKey: 'your-api-key',
  tenantId: 'your-tenant-id'
});

const options: QueryOptions = {
  Expression: 'PeriodYear eq 2024',
  Sort: 'PeriodNumber asc',
  PageSize: 50
};

const periods: PagedResult<CalendarPeriod> = await service.getCalendarPeriods(options);
```

## Configuration Options

```javascript
const service = new DataStreamService({
  baseUrl: 'https://api.datastream.fyi',  // API base URL
  apiKey: 'your-api-key',                 // Your API key
  tenantId: 'your-tenant-id',             // Your tenant ID
  timeout: 30000                          // Request timeout in ms (optional, default: 30000)
});
```

## Usage Examples

### Basic Queries

```javascript
// Get all ledger books
const books = await service.getLedgerBooks();

// Get balances with filtering
const balances = await service.getBalances({
  Expression: 'Amount gt 1000 and CurrencyCode eq "USD"',
  Sort: 'Amount desc',
  PageSize: 100
});

// Get specific fields only
const accounts = await service.getNaturalAccounts({
  Fields: 'NaturalAccountCode,NaturalAccountName,AccountType'
});
```

### Pagination

```javascript
// Get page 2 with 25 items per page
const companies = await service.getLedgerCompanies({
  PageNumber: 2,
  PageSize: 25
});

console.log(`Page ${companies.PageNumber} of ${companies.TotalPages}`);
console.log(`Has next page: ${companies.HasNextPage}`);
```

### Get All Items (Auto-Pagination)

```javascript
// Automatically fetches all pages
const allPeriods = await service.getAll(
  service.getCalendarPeriods,
  { Expression: 'PeriodYear eq 2024' }
);

console.log(`Retrieved all ${allPeriods.length} items`);
```

### Complex Filtering

```javascript
// Multiple conditions
const filteredBalances = await service.getBalances({
  Expression: 'PeriodYear eq 2024 and PeriodNumber eq 12 and Amount gt 0',
  Sort: 'FullGlAccount asc, Amount desc'
});

// Date range filtering
const journalDetails = await service.getJournalDetails({
  Expression: 'PostingDate ge "2024-01-01" and PostingDate le "2024-12-31"',
  Sort: 'PostingDate desc'
});
```

### Using Async/Await vs Promises

```javascript
// Async/Await (recommended)
async function fetchData() {
  try {
    const data = await service.getBalances({ PageSize: 10 });
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Promises
service.getBalances({ PageSize: 10 })
  .then(data => console.log(data))
  .catch(error => console.error(error));
```

## Available Methods

- `getCalendarPeriods(options)` - Calendar period information
- `getLedgerBooks(options)` - Ledger book configuration
- `getBalances(options)` - Account balances
- `getNaturalAccounts(options)` - Natural account definitions
- `getFullAccounts(options)` - Full account combinations
- `getEnvironments(options)` - Environment configuration
- `getLedgerCompanies(options)` - Company information
- `getReportRollUps(options)` - Reporting hierarchies
- `getReportingSegments(options)` - Reporting segment definitions
- `getAccountSegments(options)` - Account segment values
- `getAccountSegmentStructures(options)` - Segment structure configuration
- `getJournalDetails(options)` - Journal entry details
- `getAll(method, options)` - Auto-pagination helper

## Query Options

All methods accept an optional `QueryOptions` object:

```javascript
const options = {
  Expression: 'Amount gt 1000',           // OData-style filter
  Sort: 'Name asc, Date desc',            // Sort order
  PageNumber: 1,                          // Page number (1-based)
  PageSize: 1000,                         // Items per page
  Fields: 'Id,Name,Amount',               // Specific fields to return
  Expand: 'RelatedEntity'                 // Related entities to include
};
```

## Error Handling

```javascript
try {
  const data = await service.getBalances(options);
  console.log(data);
} catch (error) {
  if (error.name === 'DataStreamException') {
    console.log(`API Error: ${error.message}`);
    console.log(`Status: ${error.status}`);
    console.log(`Details: ${error.details}`);
  } else {
    console.log(`Unexpected error: ${error.message}`);
  }
}
```

## Direct Client Usage

For more control, use the `DataStreamClient` directly:

```javascript
const { DataStreamClient } = require('datastream-fyi-client');

const client = new DataStreamClient({
  baseUrl: 'https://api.datastream.fyi',
  apiKey: 'your-api-key',
  tenantId: 'your-tenant-id'
});

const result = await client.get('balances', {
  Expression: 'Amount gt 0',
  PageSize: 10
});

// Clean up when done
client.dispose();
```

## Browser Usage

For browser environments, you can use a bundler like webpack, rollup, or use a CDN:

```html
<script src="https://unpkg.com/axios/dist/axios.min.js"></script>
<script src="path/to/datastream-client.js"></script>
<script>
  const service = new DataStreamService({
    baseUrl: 'https://api.datastream.fyi',
    apiKey: 'your-api-key',
    tenantId: 'your-tenant-id'
  });
  
  service.getCalendarPeriods().then(data => console.log(data));
</script>
```

## Development Configuration

For local development against the API:

```javascript
const service = new DataStreamService({
  baseUrl: 'https://localhost:7092',  // Local HTTPS
  apiKey: 'dev-api-key',
  tenantId: 'dev-tenant'
});
```

## TypeScript Support

This SDK includes full TypeScript definitions. All response types and method parameters are properly typed for better development experience and IDE support.

## License

See LICENSE file for details.