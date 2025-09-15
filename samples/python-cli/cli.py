from __future__ import annotations

import argparse
import json
import os
from typing import Any, Dict, List

from dotenv import load_dotenv
from tabulate import tabulate

from datastream_fyi import DataStreamClient, DataStreamError
from datastream_fyi import balances as balances_mod


DEFAULT_COLUMNS = [
    "companyCode",
    "calendarCode",
    "periodYear",
    "periodNumber",
    "glAccount",
    "fullGlAccount",
    "amountWithSign",
    "currencyCode",
]


def get_client_from_args(args: argparse.Namespace) -> DataStreamClient:
    load_dotenv()
    base_url = args.base_url or os.getenv("API_BASE_URL")
    api_key = args.api_key or os.getenv("API_KEY")
    tenant_id = args.tenant_id or os.getenv("TENANT_ID")
    return DataStreamClient(
        base_url=base_url or "",
        api_key=api_key or "",
        tenant_id=tenant_id or "",
        timeout=float(args.timeout),
    )


def balances_list(args: argparse.Namespace) -> int:
    client = get_client_from_args(args)

    if args.all:
        # Stream all items across pages
        items = list(
            balances_mod.iter_balances(
                client,
                page_size=int(args.page_size),
                sort=args.sort,
                expression=args.expression,
                fields=args.fields,
                expand=args.expand,
            )
        )
        output = {"items": items, "pageNumber": 1, "pageSize": int(args.page_size), "totalCount": len(items)}
    else:
        output = balances_mod.list_balances(
            client,
            page_size=int(args.page_size),
            page_number=int(args.page_number),
            sort=args.sort,
            expression=args.expression,
            fields=args.fields,
            expand=args.expand,
        )

    if args.format == "json":
        print(json.dumps(output, indent=2, default=str))
    else:
        items = output.get("items") or []
        columns = args.columns.split(",") if args.columns else DEFAULT_COLUMNS
        rows: List[List[Any]] = []
        total = 0.0 if args.sum else None
        for it in items:
            if args.sum:
                amt = it.get("amountWithSign")
                if isinstance(amt, (int, float)):
                    total = (total or 0.0) + float(amt)
            rows.append([it.get(col, "") for col in columns])

        print(tabulate(rows, headers=columns, tablefmt="github"))
        if args.sum:
            print("\nSum(amountWithSign) for shown rows:", f"{total:.2f}")

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="DataStream FYI - Python app for querying balances",
    )
    parser.add_argument("--base-url", help="API base URL (or set API_BASE_URL)")
    parser.add_argument("--api-key", help="API key (or set API_KEY)")
    parser.add_argument("--tenant-id", help="Tenant id (or set TENANT_ID)")
    parser.add_argument("--timeout", default=30, help="HTTP timeout in seconds", type=float)

    subparsers = parser.add_subparsers(dest="command")

    # balances list
    balances = subparsers.add_parser("balances", help="Balances related commands")
    balances_sub = balances.add_subparsers(dest="subcommand")

    balances_list_cmd = balances_sub.add_parser("list", help="List balances with filtering/sorting")
    balances_list_cmd.add_argument("--page-size", type=int, default=50, help="Page size (required by API)")
    balances_list_cmd.add_argument("--page-number", type=int, default=1, help="Page number (required by API)")
    balances_list_cmd.add_argument("--sort", help="Sort expression, e.g. 'amountWithSign desc, companyCode asc'")
    balances_list_cmd.add_argument(
        "--expression",
        help=(
            "Filter expression for server-side filtering. For finance examples see README.\n"
            "Example: companyCode == '100' and periodYear == 2024 and periodNumber in (1,2,3) and amountWithSign > 0"
        ),
    )
    balances_list_cmd.add_argument("--fields", help="Comma-separated fields to select")
    balances_list_cmd.add_argument("--expand", help="Comma-separated related fields to expand")
    balances_list_cmd.add_argument("--all", action="store_true", help="Fetch all pages")
    balances_list_cmd.add_argument("--format", choices=["table", "json"], default="table", help="Output format")
    balances_list_cmd.add_argument(
        "--columns",
        help=f"Comma-separated column list for table output (default: {','.join(DEFAULT_COLUMNS)})",
    )
    balances_list_cmd.add_argument("--sum", action="store_true", help="Compute sum(amountWithSign) for shown rows")
    balances_list_cmd.set_defaults(func=balances_list)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if getattr(args, "func", None) is None:
        parser.print_help()
        return 2

    try:
        return args.func(args)
    except DataStreamError as e:
        # Avoid printing secrets
        msg = f"Error: {e}"
        if e.status_code:
            msg += f" (HTTP {e.status_code})"
        print(msg)
        if e.details:
            try:
                print(json.dumps(e.details, indent=2))
            except Exception:
                print(e.details)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
