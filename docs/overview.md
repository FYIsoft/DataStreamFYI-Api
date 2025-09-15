# DataStream FYI Overview

DataStream FYI is FYIsoft''s unified financial data feed. It exposes standardized REST APIs that let you:

- stream balances, journals, and segment metadata from FYIsoft ERP/reporting platforms;
- embed FYIsoft data into your analytics, planning, and operational applications;
- keep your downstream warehouses in sync using deterministic paging and filters.

The authoritative reference for endpoints, schemas, and live try-it experiences lives at **https://datastream.fyisoft.com/**. This repository complements that site with context, best practices, and source-controlled samples so you can accelerate integration work.

## Architecture At A Glance
- **Tenants** scope your data. Every request must include a tenant identifier.
- **API Keys** authenticate your service or application. Rotate them regularly and pair with tenant scopes.
- **REST + JSON**: The API uses JSON payloads, standard HTTP verbs, and predictable response envelopes with paging metadata.
- **Query Engine**: Most list endpoints support server-side filtering, ordering, and field selection using the expression syntax documented on the portal.

## How To Use This Repository
- Start with the [getting started guide](getting-started.md) for a first call walkthrough.
- Review [authentication](authentication.md) to wire up headers correctly.
- Browse the [SDK catalog](sdk-overview.md) or [samples index](samples.md) when you are ready to code.
- Share feedback or improvements via pull requests (see [contributing](contributing.md)).

Need a business or partnership overview? Jump to [partner integration guide](partner-integration.md).
