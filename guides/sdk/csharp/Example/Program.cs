using Fyi.DataStream.Client;

// Example 1: Basic Usage
Console.WriteLine("=== DataStream FYI Client SDK Examples ===\n");

// Initialize the service
var service = new DataStreamService(
    baseUrl: "https://localhost:7092",  // Use your API URL
    apiKey: "your-api-key",
    tenantId: "your-tenant-id"
);

// Example 2: Get Calendar Periods for 2024
Console.WriteLine("Example: Calendar Periods for 2024");
Console.WriteLine("-".PadRight(40, '-'));

try
{
    var periods = await service.GetCalendarPeriodsAsync(new QueryOptions
    {
        Expression = "PeriodYear eq 2024",
        Sort = "PeriodNumber asc",
        PageSize = 12
    });

    Console.WriteLine($"Found {periods.TotalCount} periods for 2024");
    foreach (var period in periods.Items.Take(3))
    {
        Console.WriteLine($"  Period {period.PeriodNumber}: {period.PeriodStartDate:MMM dd} - {period.PeriodEndDate:MMM dd, yyyy}");
    }
}
catch (DataStreamException ex)
{
    Console.WriteLine($"Error: {ex.Message}");
}

// Example 3: Get High-Value Balances
Console.WriteLine("\nExample: High-Value USD Balances");
Console.WriteLine("-".PadRight(40, '-'));

try
{
    var balances = await service.GetBalancesAsync(new QueryOptions
    {
        Expression = "Amount gt 10000 and CurrencyCode eq 'USD'",
        Sort = "Amount desc",
        PageSize = 5
    });

    Console.WriteLine($"Found {balances.TotalCount} high-value balances");
    foreach (var balance in balances.Items)
    {
        Console.WriteLine($"  {balance.FullGlAccount}: ${balance.Amount:N2}");
    }
}
catch (DataStreamException ex)
{
    Console.WriteLine($"Error: {ex.Message}");
}

// Example 4: Pagination
Console.WriteLine("\nExample: Paginated Ledger Companies");
Console.WriteLine("-".PadRight(40, '-'));

try
{
    var companies = await service.GetLedgerCompaniesAsync(new QueryOptions
    {
        PageNumber = 1,
        PageSize = 10
    });

    Console.WriteLine($"Page {companies.PageNumber} of {companies.TotalPages}");
    Console.WriteLine($"Showing {companies.Items.Count} of {companies.TotalCount} companies");
    
    foreach (var company in companies.Items.Take(3))
    {
        Console.WriteLine($"  {company.CompanyCode}: {company.CompanyName}");
    }
    
    if (companies.HasNextPage)
    {
        Console.WriteLine("  ... more pages available");
    }
}
catch (DataStreamException ex)
{
    Console.WriteLine($"Error: {ex.Message}");
}

// Example 5: Get All Items with Auto-Pagination
Console.WriteLine("\nExample: Get All Active Environments");
Console.WriteLine("-".PadRight(40, '-'));

try
{
    var allEnvironments = await service.GetAllAsync(
        service.GetEnvironmentsAsync,
        new QueryOptions { Expression = "IsActive eq true" }
    );

    Console.WriteLine($"Retrieved all {allEnvironments.Count} active environments:");
    foreach (var env in allEnvironments)
    {
        Console.WriteLine($"  {env.EnvironmentId}: {env.EnvironmentName}");
    }
}
catch (DataStreamException ex)
{
    Console.WriteLine($"Error: {ex.Message}");
}

// Example 6: Complex Query with Multiple Filters
Console.WriteLine("\nExample: Q4 2024 Journal Details");
Console.WriteLine("-".PadRight(40, '-'));

try
{
    var journalDetails = await service.GetJournalDetailsAsync(new QueryOptions
    {
        Expression = "PostingDate ge '2024-10-01' and PostingDate le '2024-12-31' and Amount gt 0",
        Sort = "PostingDate desc, Amount desc",
        PageSize = 10,
        Fields = "JournalNumber,LineNumber,Amount,Description,PostingDate"
    });

    Console.WriteLine($"Found {journalDetails.TotalCount} Q4 journal entries");
    foreach (var detail in journalDetails.Items.Take(3))
    {
        Console.WriteLine($"  {detail.JournalNumber}-{detail.LineNumber}: ${detail.Amount:N2} on {detail.PostingDate:yyyy-MM-dd}");
    }
}
catch (DataStreamException ex)
{
    Console.WriteLine($"Error: {ex.Message}");
}

Console.WriteLine("\n=== Examples Complete ===");