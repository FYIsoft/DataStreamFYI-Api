# Partner Integration Guide

Partners embed DataStream FYI into their products to deliver composite financial insights. This guide highlights integration patterns, certification expectations, and go-to-market checkpoints.

## Typical Partner Workflows
1. **Discovery:** Align on supported datasets (balances, journals, segments) and update cadence.
2. **Security Design:** Map customer tenancy to your identity model. Decide whether each customer brings their own API key (BYOK) or you broker access.
3. **Implementation:** Build on top of the SDKs or REST endpoints. Validate pagination, filtering, and error handling in automated tests.
4. **Certification:** Share test evidence with FYIsoft (smoke tests, load tests, security review).
5. **Launch:** Document joint support flows and publish mutual release notes.

## Security Best Practices
- Store tenant secrets in per-customer vault entries. Never co-mingle keys across tenants.
- Propagate the API''s `x-request-id` into your logs for traceability.
- Enforce least privilege in your infrastructure—only integration services should hold FYIsoft keys.
- Rotate secrets on a shared schedule and notify FYIsoft ahead of breaking changes.

## Data Handling Requirements
- Cache responses only when necessary, and respect FYIsoft data retention policies.
- Provide customers with visibility into refresh times and last successful syncs.
- Support customer-initiated revocation. When a key is revoked, fail fast with actionable messaging.

## Certification Checklist
- ✅ Automated integration test suite covering authentication, pagination, and error recovery.
- ✅ Observability wired (request IDs, latency, error rates).
- ✅ Support runbook documented with escalation contacts.
- ✅ Customer configuration UI validated for accessibility and usability.

## Collaboration Assets
- Use this repository for shared documentation and sample contributions.
- Reference the [API documentation](https://datastream.fyisoft.com/) for the canonical contract.
- Coordinate roadmap plans through your FYIsoft partner manager.

Questions? Reach out to partners@fyisoft.com with the subject line “DataStream Integration”.
