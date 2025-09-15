// DataStream FYI — Power Query (M) example for Power BI Desktop
// Fetches paged results from GET /api/journal-details and flattens items
//
// How to use:
// 1) Replace the placeholder values for BaseUrl, ApiKey, and TenantId below
//    or convert them to Power BI Parameters (Manage Parameters) and reference here.
// 2) In Power BI Desktop: Get Data -> Blank Query -> Advanced Editor -> paste this file.
// 3) Set Data Source Settings for the BaseUrl host to Anonymous (headers carry the auth) and accept.
// 4) Adjust Expression/Sort/Fields/Expand as needed.

let
    // ---- Configuration (replace or bind to Parameters) ----
    BaseUrl    = "https://your-api-host",   // e.g. https://api.yourcompany.com or https://localhost:5001
    ApiKey     = "your-api-key",            // x-api-key value
    TenantId   = "your-tenant-id",          // x-api-tenantid value

    // Optional query controls
    PageSize   = 500,                        // tune based on server limits/perf
    Sort       = null,                       // e.g. "glEffectiveDate desc"
    Expression = null,                       // e.g. "periodYear eq 2025 and periodNumber le 6"
    Fields     = null,                       // e.g. "environmentId,fullGlAccount,amount,glEffectiveDate"
    Expand     = null,                       // rarely used here; included for parity with API

    // ---- Internal helpers ----
    Headers = [
        #"x-api-key"      = ApiKey,
        #"x-api-tenantid" = TenantId
    ],

    BuildQueryRecord = (page as number) as record =>
        let
            base = [ PageSize = PageSize, PageNumber = page ],
            withSort = if Sort <> null and Sort <> "" then base & [ Sort = Sort ] else base,
            withExpr = if Expression <> null and Expression <> "" then withSort & [ Expression = Expression ] else withSort,
            withFlds = if Fields <> null and Fields <> "" then withExpr & [ Fields = Fields ] else withExpr,
            withExpd = if Expand <> null and Expand <> "" then withFlds & [ Expand = Expand ] else withFlds
        in
            withExpd,

    FetchPage = (page as number) as record =>
        let
            response = Json.Document(
                Web.Contents(
                    BaseUrl,
                    [
                        RelativePath = "api/journal-details",
                        Query        = BuildQueryRecord(page),
                        Headers      = Headers
                    ]
                )
            ),
            items    = try Record.Field(response, "items") otherwise {},
            // Prefer hasNextPage if present; otherwise fall back to totalPages or item count heuristic
            hasNext  = try Record.Field(response, "hasNextPage") otherwise (
                          try let totalPages = Record.Field(response, "totalPages") in page < totalPages otherwise 
                          let count = if items is list then List.Count(items) else 0 in count = PageSize
                       )
        in
            [ items = if items is list then items else {}, hasNext = hasNext ],

    // ---- Pagination ----
    Pages = List.Generate(
        () => [ i = 1, r = FetchPage(1) ],
        each true,
        each let nextIndex = [i] + 1 in if [r][hasNext] then [ i = nextIndex, r = FetchPage(nextIndex) ] else null,
        each [ r ]
    ),

    // Combine all page item lists
    ItemsLists = List.Transform(Pages, each Record.Field(_, "items")),
    AllItems   = if List.IsEmpty(ItemsLists) then {} else List.Combine(ItemsLists),

    // Build a dynamic table from records; handles evolving schemas
    Result = if List.IsEmpty(AllItems)
        then #table({}, {})
        else Table.FromRecords(AllItems)
in
    Result
