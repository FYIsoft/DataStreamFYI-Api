# DataStream FYI .NET Client SDK

Official .NET client SDK for the DataStream FYI API, providing a comprehensive and strongly-typed interface for accessing financial data.

## Features

- **Strongly Typed**: All API responses are mapped to strongly-typed C# models
- **Fluent Query Builder**: Intuitive query building with LINQ-style syntax
- **Async/Await Support**: Full async/await pattern support for modern .NET applications
- **Dependency Injection**: Built-in support for Microsoft.Extensions.DependencyInjection
- **Retry & Circuit Breaker**: Automatic retry logic and circuit breaker patterns
- **Comprehensive Error Handling**: Detailed exception handling with specific error types
- **Configuration Support**: Flexible configuration through appsettings.json or code
- **Pagination Support**: Built-in pagination for large result sets
- **Authentication**: Seamless API key and tenant-based authentication

## Installation

```bash
# Via Package Manager Console
Install-Package Fyi.DataStream.Client

# Via .NET CLI
dotnet add package Fyi.DataStream.Client
```

## Quick Start

### Configuration

Add the following to your `appsettings.json`:

```json
{
  "DataStreamClient": {
    "BaseUrl": "https://api.datastream.fyi",
    "ApiKey": "your-api-key-here",
    "TenantId": "your-tenant-id",
    "DefaultEnvironmentId": "your-environment-id",
    "TimeoutSeconds": 30,
    "RetryAttempts": 3,
    "DefaultPageSize": 100
  }
}
```

### Dependency Injection Setup

```csharp
using Fyi.DataStream.Client.Extensions;

// In Program.cs or Startup.cs
builder.Services.AddDataStreamClient(builder.Configuration);
```

### Basic Usage

```csharp
using Fyi.DataStream.Client;
using Fyi.DataStream.Client.QueryBuilders;

public class FinancialReportingService
{
    private readonly DataStreamClient _client;

    public FinancialReportingService(DataStreamClient client)
    {
        _client = client;
    }

    public async Task<List<Balance>> GetAccountBalancesAsync()
    {
        // Simple query
        var balances = await _client.Balances.QueryAsync();
        return balances.Items.ToList();
    }

    public async Task<List<Balance>> GetCurrentYearBalancesAsync()
    {
        // Fluent query building
        var query = QueryBuilder.For<Balance>()
            .Where($"periodYear eq {DateTime.Now.Year}")
            .Where("endingBalance ne 0")
            .OrderBy("accountId")
            .WithPageSize(500)
            .Build();

        var result = await _client.Balances.QueryAsync(query);
        return result.Items.ToList();
    }
}
```

## Entity Types

The SDK provides strongly-typed models for all DataStream entities:

- **CalendarPeriod**: Financial calendar periods and date ranges
- **LedgerBook**: Ledger book definitions and configurations
- **Balance**: Account balances with period and currency details
- **NaturalAccount**: Chart of accounts natural account definitions
- **FullAccount**: Complete account structures with segments
- **Environment**: Environment and tenant configurations
- **LedgerCompany**: Company structures and hierarchies
- **ReportRollUp**: Financial statement roll-up configurations
- **ReportingSegment**: Segment reporting structures
- **AccountSegment**: Account segment value definitions
- **AccountSegmentStructure**: Segment structure configurations
- **JournalDetail**: Transaction and journal entry details

## Query Building

The SDK includes a powerful fluent query builder for constructing complex queries:

```csharp
var query = QueryBuilder.For<Balance>()
    .Where("ledgerBookId eq 'MAIN'")
    .Where("periodYear ge 2024")
    .OrderBy("accountId")
    .OrderBy("periodNumber", descending: true)
    .Select("accountId", "endingBalance", "netChange")
    .Include("Account", "LedgerBook")
    .ForEnvironment("PRODUCTION")
    .WithPageSize(100)
    .WithPageNumber(1)
    .Build();

var balances = await client.Balances.QueryAsync(query);
```

### Lambda Expression Support

```csharp
var query = QueryBuilder.For<CalendarPeriod>()
    .Where(p => p.PeriodYear == 2024 && p.CalendarId == 1)
    .OrderBy(p => p.PeriodStartDate)
    .Select(p => p.PeriodYear, p => p.PeriodNumber, p => p.PeriodDescription)
    .Build();
```

## Service Methods

Each entity service provides comprehensive CRUD and query operations:

```csharp
// Calendar Periods
var currentPeriod = await client.CalendarPeriods.GetCurrentPeriodAsync(calendarId: 1);
var yearPeriods = await client.CalendarPeriods.GetByYearAsync(calendarId: 1, year: 2024);

// Account Balances
var accountBalance = await client.Balances.GetBalanceAsync("MAIN", "1100", 1, 2024, 12);
var trialBalance = await client.Balances.GetTrialBalanceAsync("MAIN", 1, 2024, 12);

// Natural Accounts
var assets = await client.NaturalAccounts.GetByTypeAsync("Asset");
var activeAccounts = await client.NaturalAccounts.GetActiveAsync();

// Ledger Books
var mainBook = await client.LedgerBooks.GetAsync("MAIN");
var companyBooks = await client.LedgerBooks.GetByCompanyAsync("ACME");
```

## Error Handling

The SDK provides specific exception types for different error scenarios:

```csharp
try
{
    var balance = await client.Balances.GetBalanceAsync("MAIN", "1100", 1, 2024, 12);
}
catch (DataStreamAuthenticationException ex)
{
    // Handle authentication errors
    Console.WriteLine($"Authentication failed: {ex.Message}");
}
catch (DataStreamNotFoundException ex)
{
    // Handle not found errors
    Console.WriteLine($"Resource not found: {ex.Message}");
}
catch (DataStreamValidationException ex)
{
    // Handle validation errors
    Console.WriteLine($"Validation error: {ex.Message}");
    if (ex.ValidationErrors != null)
    {
        foreach (var error in ex.ValidationErrors)
        {
            Console.WriteLine($"Field {error.Key}: {string.Join(", ", error.Value)}");
        }
    }
}
catch (DataStreamException ex)
{
    // Handle general API errors
    Console.WriteLine($"API error: {ex.Message}, Status: {ex.StatusCode}");
}
```

## Configuration Options

Complete configuration reference:

```csharp
services.AddDataStreamClient(options =>
{
    options.BaseUrl = "https://api.datastream.fyi";
    options.ApiKey = "your-api-key";
    options.TenantId = "your-tenant-id";
    options.DefaultEnvironmentId = "production";
    
    // HTTP settings
    options.TimeoutSeconds = 30;
    options.ValidateSsl = true;
    
    // Retry settings
    options.RetryAttempts = 3;
    options.RetryDelayMs = 1000;
    options.UseExponentialBackoff = true;
    
    // Pagination settings
    options.DefaultPageSize = 100;
    options.MaxPageSize = 1000;
    
    // Custom headers
    options.CustomHeaders.Add("X-Custom-Header", "Value");
});
```

## Advanced Usage

### Pagination

```csharp
async Task<List<Balance>> GetAllBalancesAsync()
{
    var allBalances = new List<Balance>();
    var pageNumber = 1;
    PagedResult<Balance> result;
    
    do
    {
        var query = QueryBuilder.For<Balance>()
            .WithPageSize(1000)
            .WithPageNumber(pageNumber)
            .Build();
            
        result = await client.Balances.QueryAsync(query);
        allBalances.AddRange(result.Items);
        pageNumber++;
        
    } while (result.HasNextPage);
    
    return allBalances;
}
```

### Connection Testing

```csharp
var isConnected = await client.TestConnectionAsync();
if (!isConnected)
{
    throw new InvalidOperationException("Unable to connect to DataStream API");
}

var apiInfo = await client.GetApiInfoAsync();
var healthStatus = await client.GetHealthStatusAsync();
```

### Manual HTTP Client Configuration

```csharp
services.AddHttpClient<DataStreamClient>(client =>
{
    client.Timeout = TimeSpan.FromSeconds(60);
    client.DefaultRequestHeaders.Add("User-Agent", "MyApp/1.0");
})
.ConfigurePrimaryHttpMessageHandler(() => new HttpClientHandler()
{
    ServerCertificateCustomValidationCallback = (message, cert, chain, errors) => true
});
```

## Building and Testing

```bash
# Build the solution
dotnet build

# Run tests
dotnet test

# Pack for NuGet
dotnet pack --configuration Release
```

## API Documentation

For detailed API documentation, visit: [https://docs.datastream.fyi](https://docs.datastream.fyi)

## Support

- **Issues**: [GitHub Issues](https://github.com/SuiteFYI/DataStreamFYI/issues)
- **Documentation**: [Developer Portal](https://developers.datastream.fyi)
- **Support**: [support@datastream.fyi](mailto:support@datastream.fyi)

## License

This SDK is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Note**: This SDK requires .NET 9.0 or later and is compatible with all .NET implementations that support .NET Standard 2.1.