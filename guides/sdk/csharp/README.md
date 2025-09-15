# DataStream FYI .NET Client SDK

A simple .NET client library for accessing the DataStream FYI API.

## Installation

```bash
dotnet add package Fyi.DataStream.Client
```

## Quick Start

```csharp
using Fyi.DataStream.Client;

// Initialize the service
var service = new DataStreamService(
    baseUrl: "https://api.datastream.fyi",
    apiKey: "your-api-key",
    tenantId: "your-tenant-id"
);

// Get calendar periods
var periods = await service.GetCalendarPeriodsAsync(new QueryOptions
{
    Expression = "PeriodYear eq 2024",
    Sort = "PeriodNumber asc",
    PageSize = 50
});

Console.WriteLine($"Found {periods.TotalCount} periods");
foreach (var period in periods.Items)
{
    Console.WriteLine($"{period.PeriodDescription}: {period.PeriodStartDate:yyyy-MM-dd}");
}
```

## Usage Examples

### Basic Queries

```csharp
// Get all ledger books
var books = await service.GetLedgerBooksAsync();

// Get balances with filtering
var balances = await service.GetBalancesAsync(new QueryOptions
{
    Expression = "Amount gt 1000 and CurrencyCode eq 'USD'",
    Sort = "Amount desc",
    PageSize = 100
});

// Get specific fields only
var accounts = await service.GetNaturalAccountsAsync(new QueryOptions
{
    Fields = "NaturalAccountCode,NaturalAccountName,AccountType"
});
```

### Pagination

```csharp
// Get page 2 with 25 items per page
var companies = await service.GetLedgerCompaniesAsync(new QueryOptions
{
    PageNumber = 2,
    PageSize = 25
});

Console.WriteLine($"Page {companies.PageNumber} of {companies.TotalPages}");
Console.WriteLine($"Has next page: {companies.HasNextPage}");
```

### Get All Items (Auto-Pagination)

```csharp
// Automatically fetches all pages
var allPeriods = await service.GetAllAsync(
    service.GetCalendarPeriodsAsync,
    new QueryOptions { Expression = "PeriodYear eq 2024" }
);

Console.WriteLine($"Retrieved all {allPeriods.Count} items");
```

### Complex Filtering

```csharp
// Multiple conditions
var filteredBalances = await service.GetBalancesAsync(new QueryOptions
{
    Expression = "PeriodYear eq 2024 and PeriodNumber eq 12 and Amount gt 0",
    Sort = "FullGlAccount asc, Amount desc"
});

// Date range filtering
var journalDetails = await service.GetJournalDetailsAsync(new QueryOptions
{
    Expression = "PostingDate ge '2024-01-01' and PostingDate le '2024-12-31'",
    Sort = "PostingDate desc"
});
```

## Available Endpoints

- `GetCalendarPeriodsAsync()` - Calendar period information
- `GetLedgerBooksAsync()` - Ledger book configuration
- `GetBalancesAsync()` - Account balances
- `GetNaturalAccountsAsync()` - Natural account definitions
- `GetFullAccountsAsync()` - Full account combinations
- `GetEnvironmentsAsync()` - Environment configuration
- `GetLedgerCompaniesAsync()` - Company information
- `GetReportRollUpsAsync()` - Reporting hierarchies
- `GetReportingSegmentsAsync()` - Reporting segment definitions
- `GetAccountSegmentsAsync()` - Account segment values
- `GetAccountSegmentStructuresAsync()` - Segment structure configuration
- `GetJournalDetailsAsync()` - Journal entry details

## Query Options

All endpoints accept a `QueryOptions` object with the following properties:

- `Expression` - OData-style filter expression (e.g., "Amount gt 1000")
- `Sort` - Sort order (e.g., "Name asc, Date desc")
- `PageNumber` - Page number (1-based)
- `PageSize` - Items per page (default: 1000)
- `Fields` - Comma-separated list of fields to return
- `Expand` - Related entities to include

## Error Handling

```csharp
try
{
    var data = await service.GetBalancesAsync(options);
}
catch (DataStreamException ex)
{
    Console.WriteLine($"Error: {ex.Message}");
    Console.WriteLine($"Details: {ex.Details}");
}
```

## Direct Client Usage

For more control, you can use the `DataStreamClient` directly:

```csharp
using var client = new DataStreamClient(
    baseUrl: "https://api.datastream.fyi",
    apiKey: "your-api-key",
    tenantId: "your-tenant-id"
);

var result = await client.GetAsync<Balance>("balances", new QueryOptions
{
    Expression = "Amount gt 0",
    PageSize = 10
});
```

## Development Configuration

For local development against the API:

```csharp
var service = new DataStreamService(
    baseUrl: "https://localhost:7092",  // Local HTTPS
    apiKey: "dev-api-key",
    tenantId: "dev-tenant"
);
```

## License

See LICENSE file for details.