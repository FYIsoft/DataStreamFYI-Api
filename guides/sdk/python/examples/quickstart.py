from data_stream_fyi_api_client import Client
from data_stream_fyi_api_client.api.calendar_periods import get_calendar_periods


def main() -> None:
    base_url = "https://your-api-host"  # e.g., https://api.yourcompany.com or https://localhost:5001
    api_key = "your-api-key"
    tenant_id = "your-tenant-id"

    client = Client(
        base_url=base_url,
        headers={
            "x-api-key": api_key,
            "x-api-tenantid": tenant_id,
        },
    )

    with client as c:
        result = get_calendar_periods.sync(
            client=c,
            page_size=5,
            page_number=1,
        )
        print(result)


if __name__ == "__main__":
    main()

