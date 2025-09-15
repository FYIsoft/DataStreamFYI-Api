# Data Products

The API surface is organized around a small set of financial data domains. Use this guide to pick the endpoints that match your integration goals. Full schema references remain on the portal.

## Balances
- **Endpoint:** `GET /api/balances`
- **Use cases:** Trial balance exports, financial statement automation, analytics refreshes.
- **Key fields:** `companyCode`, `periodYear`, `periodNumber`, `glAccount`, `fullGlAccount`, `amountWithSign`, `currencyCode`.
- **Notes:** Supports expressions on GL segments and period attributes. Combine with journals for reconciliation workflows.

## Journals
- **Endpoint:** `GET /api/journals`
- **Use cases:** Drill-through reporting, audit support, transaction roll-ups.
- **Key fields:** `journalNumber`, `journalType`, `postingDate`, `amount`, `description`, `dimensions`.
- **Notes:** Pagination sizes are smaller due to transaction volume. Use `modifiedOn` filters for incremental syncs.

## Calendar Periods
- **Endpoint:** `GET /api/calendar-periods`
- **Use cases:** Aligning external reporting calendars, building slicers in BI tools.
- **Key fields:** `calendarCode`, `periodNumber`, `periodYear`, `startDate`, `endDate`, `isClosed`.

## Reporting Segments
- **Endpoint:** `GET /api/reporting-segments`
- **Use cases:** Populate drop-downs, validate GL segment combinations, enforce security.
- **Key fields:** `segment`, `value`, `description`, `isActive`.

## Metadata & Utilities
- **Health:** `GET /api/health` – verify availability.
- **Companies:** `GET /api/companies` – list companies/tenants available to the caller.

For experimental or upcoming surfaces, track release notes in the portal or subscribe to FYIsoft update communications.

Need to connect these datasets in Power BI or other BI tools? See the [partner integration guide](partner-integration.md) and the [Power BI artifacts](../sdks/powerbi/README.md).
