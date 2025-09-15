using System.Net.Http.Headers;
using System.Text.Json;

namespace Fyi.DataStream.Client;

public class DataStreamClient : IDisposable
{
    private readonly HttpClient _httpClient;
    private readonly JsonSerializerOptions _jsonOptions;

    public DataStreamClient(string baseUrl, string apiKey, string tenantId)
    {
        _httpClient = new HttpClient
        {
            BaseAddress = new Uri(baseUrl.TrimEnd('/') + "/")
        };
        
        _httpClient.DefaultRequestHeaders.Add("x-api-key", apiKey);
        _httpClient.DefaultRequestHeaders.Add("x-api-tenantid", tenantId);
        _httpClient.DefaultRequestHeaders.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));
        
        _jsonOptions = new JsonSerializerOptions
        {
            PropertyNameCaseInsensitive = true
        };
    }

    public async Task<PagedResult<T>> GetAsync<T>(string endpoint, QueryOptions? options = null)
    {
        var url = BuildUrl(endpoint, options);
        var response = await _httpClient.GetAsync(url);
        
        if (!response.IsSuccessStatusCode)
        {
            var error = await response.Content.ReadAsStringAsync();
            throw new DataStreamException($"API request failed: {response.StatusCode}", error);
        }
        
        var content = await response.Content.ReadAsStringAsync();
        var result = JsonSerializer.Deserialize<PagedResult<T>>(content, _jsonOptions);
        
        return result ?? new PagedResult<T>();
    }

    private string BuildUrl(string endpoint, QueryOptions? options)
    {
        if (options == null)
            return $"api/{endpoint}";
            
        var queryParams = new List<string>();
        
        if (!string.IsNullOrEmpty(options.Expression))
            queryParams.Add($"Expression={Uri.EscapeDataString(options.Expression)}");
            
        if (!string.IsNullOrEmpty(options.Sort))
            queryParams.Add($"Sort={Uri.EscapeDataString(options.Sort)}");
            
        if (options.PageNumber.HasValue)
            queryParams.Add($"PageNumber={options.PageNumber}");
            
        if (options.PageSize.HasValue)
            queryParams.Add($"PageSize={options.PageSize}");
            
        if (!string.IsNullOrEmpty(options.Fields))
            queryParams.Add($"Fields={Uri.EscapeDataString(options.Fields)}");
            
        if (!string.IsNullOrEmpty(options.Expand))
            queryParams.Add($"Expand={Uri.EscapeDataString(options.Expand)}");
            
        var queryString = queryParams.Count > 0 ? "?" + string.Join("&", queryParams) : "";
        return $"api/{endpoint}{queryString}";
    }

    public void Dispose()
    {
        _httpClient?.Dispose();
    }
}

public class QueryOptions
{
    public string? Expression { get; set; }
    public string? Sort { get; set; }
    public int? PageNumber { get; set; }
    public int? PageSize { get; set; }
    public string? Fields { get; set; }
    public string? Expand { get; set; }
}

public class PagedResult<T>
{
    public List<T> Items { get; set; } = new();
    public int PageNumber { get; set; }
    public int PageSize { get; set; }
    public int TotalCount { get; set; }
    public int TotalPages { get; set; }
    public bool HasPreviousPage { get; set; }
    public bool HasNextPage { get; set; }
}

public class DataStreamException : Exception
{
    public string? Details { get; }
    
    public DataStreamException(string message, string? details = null) : base(message)
    {
        Details = details;
    }
}