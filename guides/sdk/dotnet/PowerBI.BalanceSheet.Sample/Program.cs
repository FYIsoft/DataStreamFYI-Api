using System.Net.Http.Headers;
using System.Net.Http.Json;
using Microsoft.PowerBI.Api;
using Microsoft.PowerBI.Api.Models;
using Microsoft.Rest;
using Microsoft.Identity.Client;
using System.Text.Json;

// Data models matching the API
public record PagedResult<T>(IReadOnlyList<T>? Items, int PageNumber, int PageSize, int TotalCount, int TotalPages, bool HasPreviousPage, bool HasNextPage);
public record Balance(
    string? EnvironmentId,
    string? BookCode,
    string? FullGlAccount,
    string? CompanyCode,
    string? GlAccount,
    string? Segment1,
    string? Segment2,
    string? Segment3,
    string? Segment4,
    string? Segment5,
    string? Segment6,
    string? Segment7,
    string? Segment8,
    string? Segment9,
    string? Segment10,
    string? Segment11,
    string? Segment12,
    double? Amount,
    double? AmountWithSign,
    DateTimeOffset? GlEffectiveDate,
    string? JournalNumber,
    string? JournalDescription,
    int? LineNumber,
    string? LineDescription,
    double? Quantity,
    string? CurrencyCode,
    string? JournalCode,
    string? Reference01,
    string? Reference02,
    string? Reference03,
    int? AccountType,
    int? CalendarId,
    string? CalendarCode,
    int? PeriodYear,
    int? PeriodNumber,
    int? PeriodQuarter,
    string? AccountTypeDescription,
    string? AccountCategory
);

// Configuration via environment variables
static class Env
{
    public static readonly string DataStreamBaseUrl = Get("DATASTREAMFYI_BASE_URL", required: true);
    public static readonly string DataStreamApiKey = Get("DATASTREAMFYI_API_KEY", required: true);
    public static readonly string DataStreamTenantId = Get("DATASTREAMFYI_TENANT_ID", required: true);

    public static readonly string AadTenantId = Get("PBI_TENANT_ID", required: true);
    public static readonly string AadClientId = Get("PBI_CLIENT_ID", required: true);
    public static readonly string AadClientSecret = Get("PBI_CLIENT_SECRET", required: true);
    public static readonly string WorkspaceId = Get("PBI_WORKSPACE_ID", required: true);

    public static readonly string? PeriodYear = Get("BALANCE_PERIOD_YEAR");
    public static readonly string? PeriodNumber = Get("BALANCE_PERIOD_NUMBER");

    private static string Get(string name, bool required = false)
    {
        var v = Environment.GetEnvironmentVariable(name);
        if (required && string.IsNullOrWhiteSpace(v))
        {
            throw new InvalidOperationException($"Missing required environment variable: {name}");
        }
        return v ?? string.Empty;
    }
}

class Program
{
    static async Task Main()
    {
        Console.WriteLine("DataStreamFYI → Power BI Balance Sheet sample\n");

        // 1) Discover target period if not provided
        (int year, int period) = await DiscoverPeriodAsync();
        Console.WriteLine($"Using period {year}-{period:D2}");

        // 2) Pull balances from DataStreamFYI API (paged)
        var balances = await FetchBalancesAsync(year, period);
        Console.WriteLine($"Fetched {balances.Count} balance rows");

        // 3) Create (or reuse) Power BI push dataset
        var pbiClient = await CreatePowerBiClientAsync();
        var workspaceId = Guid.Parse(Env.WorkspaceId);
        var datasetId = await EnsureDatasetAsync(pbiClient, workspaceId);
        Console.WriteLine($"Dataset ready: {datasetId}");

        // 4) Push rows (truncate first for idempotency)
        await TruncateTableAsync(pbiClient, workspaceId, datasetId, "Balances");
        await PushBalancesAsync(pbiClient, workspaceId, datasetId, balances);
        Console.WriteLine("Pushed rows to Power BI");

        // 5) Create a report bound to the dataset (blank shell)
        var reportInfo = await CreateReportViaRestAsync(workspaceId, datasetId, $"Balance Sheet {year}-{period:D2}");
        Console.WriteLine($"Report created: {reportInfo.name} | Id: {reportInfo.id}");
        if (!string.IsNullOrEmpty(reportInfo.webUrl))
        {
            Console.WriteLine($"Open: {reportInfo.webUrl}");
        }
    }

    public record CalendarPeriod(int? PeriodYear, int? PeriodNumber);

    static async Task<(int year, int period)> DiscoverPeriodAsync()
    {
        if (int.TryParse(Env.PeriodYear, out var y) && int.TryParse(Env.PeriodNumber, out var p))
            return (y, p);

        using var http = CreateHttpClient();
        var url = $"{Env.DataStreamBaseUrl.TrimEnd('/')}/api/calendar-periods?PageSize=1&PageNumber=1&Sort=periodYear%20desc,periodNumber%20desc";
        var page = await http.GetFromJsonAsync<PagedResult<CalendarPeriod>>(url, new System.Text.Json.JsonSerializerOptions { PropertyNameCaseInsensitive = true });
        if (page?.Items == null || page.Items.Count == 0)
            throw new InvalidOperationException("No calendar periods returned; set BALANCE_PERIOD_YEAR and BALANCE_PERIOD_NUMBER.");

        var first = page.Items[0];
        return ((first.PeriodYear ?? 0), (first.PeriodNumber ?? 0));
    }

    static HttpClient CreateHttpClient()
    {
        var http = new HttpClient();
        http.DefaultRequestHeaders.Add("x-api-key", Env.DataStreamApiKey);
        http.DefaultRequestHeaders.Add("x-api-tenantid", Env.DataStreamTenantId);
        http.DefaultRequestHeaders.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));
        return http;
    }

    static async Task<List<Balance>> FetchBalancesAsync(int year, int period)
    {
        var results = new List<Balance>();
        var page = 1;
        var pageSize = 1000;
        using var http = CreateHttpClient();

        while (true)
        {
            var url = $"{Env.DataStreamBaseUrl.TrimEnd('/')}/api/balances?PageSize={pageSize}&PageNumber={page}&Expression=periodYear%20eq%20{year}%20and%20periodNumber%20eq%20{period}";
            var resp = await http.GetAsync(url);
            resp.EnsureSuccessStatusCode();
            var paged = await resp.Content.ReadFromJsonAsync<PagedResult<Balance>>(new System.Text.Json.JsonSerializerOptions { PropertyNameCaseInsensitive = true });
            if (paged?.Items != null)
            {
                results.AddRange(paged.Items);
            }

            bool hasNext = paged?.HasNextPage ?? false;
            if (!hasNext)
                break;
            page++;
        }

        return results;
    }

    static async Task<PowerBIClient> CreatePowerBiClientAsync()
    {
        var authority = $"https://login.microsoftonline.com/{Env.AadTenantId}";
        var app = ConfidentialClientApplicationBuilder
            .Create(Env.AadClientId)
            .WithClientSecret(Env.AadClientSecret)
            .WithAuthority(new Uri(authority))
            .Build();

        var scopes = new[] { "https://analysis.windows.net/powerbi/api/.default" };
        var authResult = await app.AcquireTokenForClient(scopes).ExecuteAsync();
        var tokenCredentials = new TokenCredentials(authResult.AccessToken, "Bearer");
        return new PowerBIClient(new Uri("https://api.powerbi.com/"), tokenCredentials);
    }

    static async Task<string> EnsureDatasetAsync(PowerBIClient client, Guid workspaceId)
    {
        const string datasetName = "DataStreamFYI Balance Sheet";

        // Try to find an existing dataset
        var existing = await client.Datasets.GetDatasetsInGroupAsync(workspaceId);
        var found = existing.Value?.FirstOrDefault(d => d.Name == datasetName);
        if (found != null)
            return found.Id!;

        // Define push dataset schema
        var columns = new List<Column>
        {
            new Column(name: "fullGlAccount", dataType: "string"),
            new Column(name: "accountCategory", dataType: "string"),
            new Column(name: "companyCode", dataType: "string"),
            new Column(name: "periodYear", dataType: "Int64"),
            new Column(name: "periodNumber", dataType: "Int64"),
            new Column(name: "amountWithSign", dataType: "Double"),
        };

        var table = new Table { Name = "Balances", Columns = columns };
        var request = new CreateDatasetRequest(datasetName, new List<Table> { table }, null, null, DatasetMode.Push);
        var create = await client.Datasets.PostDatasetInGroupAsync(workspaceId, request);
        return create.Id!;
    }

    static async Task TruncateTableAsync(PowerBIClient client, Guid workspaceId, string datasetId, string tableName)
    {
        try
        {
            await client.Datasets.DeleteRowsInGroupAsync(workspaceId, datasetId, tableName);
        }
        catch (Microsoft.Rest.HttpOperationException)
        {
            // Ignore if table empty/not found
        }
    }

    static async Task PushBalancesAsync(PowerBIClient client, Guid workspaceId, string datasetId, List<Balance> balances)
    {
        const string tableName = "Balances";

        // Map to Push dataset rows (anonymous objects with matching column names)
        var rows = balances.Select(b => new
        {
            fullGlAccount = b.FullGlAccount,
            accountCategory = b.AccountCategory,
            companyCode = b.CompanyCode,
            periodYear = b.PeriodYear ?? 0,
            periodNumber = b.PeriodNumber ?? 0,
            amountWithSign = b.AmountWithSign ?? 0d
        }).ToList();

        const int batchSize = 10000; // Power BI push rows limit per request
        for (int i = 0; i < rows.Count; i += batchSize)
        {
            var batch = rows.Skip(i).Take(batchSize).ToList();
            IList<object> payload = batch.Cast<object>().ToList();
            var req = new PostRowsRequest(payload);
            await client.Datasets.PostRowsInGroupAsync(workspaceId, datasetId, tableName, req);
        }
    }

    static async Task<(string id, string name, string webUrl)> CreateReportViaRestAsync(Guid workspaceId, string datasetId, string reportName)
    {
        // Acquire app token
        var authority = $"https://login.microsoftonline.com/{Env.AadTenantId}";
        var app = ConfidentialClientApplicationBuilder
            .Create(Env.AadClientId)
            .WithClientSecret(Env.AadClientSecret)
            .WithAuthority(new Uri(authority))
            .Build();
        var scopes = new[] { "https://analysis.windows.net/powerbi/api/.default" };
        var authResult = await app.AcquireTokenForClient(scopes).ExecuteAsync();

        using var http = new HttpClient { BaseAddress = new Uri("https://api.powerbi.com/") };
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", authResult.AccessToken);

        var payload = new
        {
            datasetId = datasetId,
            name = reportName
        };
        var url = $"v1.0/myorg/groups/{workspaceId}/reports";
        using var resp = await http.PostAsJsonAsync(url, payload);
        var body = await resp.Content.ReadAsStringAsync();
        if (!resp.IsSuccessStatusCode)
        {
            throw new InvalidOperationException($"Create report failed: {(int)resp.StatusCode} {resp.ReasonPhrase} - {body}");
        }

        using var doc = JsonDocument.Parse(body);
        var root = doc.RootElement;
        var id = root.GetProperty("id").GetString() ?? string.Empty;
        var name = root.GetProperty("name").GetString() ?? string.Empty;
        var webUrl = root.TryGetProperty("webUrl", out var w) ? w.GetString() ?? string.Empty : string.Empty;
        return (id, name, webUrl);
    }
}
