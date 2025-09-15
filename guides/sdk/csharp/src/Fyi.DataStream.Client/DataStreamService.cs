namespace Fyi.DataStream.Client;

public class DataStreamService
{
    private readonly DataStreamClient _client;

    public DataStreamService(string baseUrl, string apiKey, string tenantId)
    {
        _client = new DataStreamClient(baseUrl, apiKey, tenantId);
    }

    public DataStreamService(DataStreamClient client)
    {
        _client = client;
    }

    // Calendar Periods
    public async Task<PagedResult<CalendarPeriod>> GetCalendarPeriodsAsync(QueryOptions? options = null)
        => await _client.GetAsync<CalendarPeriod>("calendar-periods", options);

    // Ledger Books
    public async Task<PagedResult<LedgerBook>> GetLedgerBooksAsync(QueryOptions? options = null)
        => await _client.GetAsync<LedgerBook>("ledger-books", options);

    // Balances
    public async Task<PagedResult<Balance>> GetBalancesAsync(QueryOptions? options = null)
        => await _client.GetAsync<Balance>("balances", options);

    // Natural Accounts
    public async Task<PagedResult<NaturalAccount>> GetNaturalAccountsAsync(QueryOptions? options = null)
        => await _client.GetAsync<NaturalAccount>("natural-accounts", options);

    // Full Accounts
    public async Task<PagedResult<FullAccount>> GetFullAccountsAsync(QueryOptions? options = null)
        => await _client.GetAsync<FullAccount>("full-accounts", options);

    // Environments
    public async Task<PagedResult<Environment>> GetEnvironmentsAsync(QueryOptions? options = null)
        => await _client.GetAsync<Environment>("environments", options);

    // Ledger Companies
    public async Task<PagedResult<LedgerCompany>> GetLedgerCompaniesAsync(QueryOptions? options = null)
        => await _client.GetAsync<LedgerCompany>("ledger-companies", options);

    // Report Roll Ups
    public async Task<PagedResult<ReportRollUp>> GetReportRollUpsAsync(QueryOptions? options = null)
        => await _client.GetAsync<ReportRollUp>("report-roll-ups", options);

    // Reporting Segments
    public async Task<PagedResult<ReportingSegment>> GetReportingSegmentsAsync(QueryOptions? options = null)
        => await _client.GetAsync<ReportingSegment>("reporting-segments", options);

    // Account Segments
    public async Task<PagedResult<AccountSegment>> GetAccountSegmentsAsync(QueryOptions? options = null)
        => await _client.GetAsync<AccountSegment>("account-segments", options);

    // Account Segment Structures
    public async Task<PagedResult<AccountSegmentStructure>> GetAccountSegmentStructuresAsync(QueryOptions? options = null)
        => await _client.GetAsync<AccountSegmentStructure>("account-segment-structures", options);

    // Journal Details
    public async Task<PagedResult<JournalDetail>> GetJournalDetailsAsync(QueryOptions? options = null)
        => await _client.GetAsync<JournalDetail>("journal-details", options);

    // Helper method to get all pages
    public async Task<List<T>> GetAllAsync<T>(Func<QueryOptions?, Task<PagedResult<T>>> getMethod, QueryOptions? baseOptions = null)
    {
        var allItems = new List<T>();
        var options = baseOptions ?? new QueryOptions();
        options.PageNumber = 1;
        options.PageSize ??= 1000;

        PagedResult<T> result;
        do
        {
            result = await getMethod(options);
            allItems.AddRange(result.Items);
            options.PageNumber++;
        } while (result.HasNextPage);

        return allItems;
    }
}