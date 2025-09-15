from __future__ import annotations

from typing import Any, Dict, Generator, Optional

from .client import DataStreamClient


BALANCES_PATH = "/api/balances"


def list_balances(
    client: DataStreamClient,
    *,
    page_size: int = 50,
    page_number: int = 1,
    sort: Optional[str] = None,
    expression: Optional[str] = None,
    fields: Optional[str] = None,
    expand: Optional[str] = None,
) -> Dict[str, Any]:
    """Fetch a single page of balances.

    Query params per swagger:
    - PageSize (required)
    - PageNumber (required)
    - Sort, Expression, Fields, Expand (optional)
    """
    params: Dict[str, Any] = {
        "PageSize": int(page_size),
        "PageNumber": int(page_number),
    }
    if sort:
        params["Sort"] = sort
    if expression:
        params["Expression"] = expression
    if fields:
        params["Fields"] = fields
    if expand:
        params["Expand"] = expand
    return client.get(BALANCES_PATH, params=params)


def iter_balances(
    client: DataStreamClient,
    *,
    page_size: int = 200,
    sort: Optional[str] = None,
    expression: Optional[str] = None,
    fields: Optional[str] = None,
    expand: Optional[str] = None,
) -> Generator[Dict[str, Any], None, None]:
    """Iterate over all balances across pages."""
    params: Dict[str, Any] = {"PageSize": int(page_size), "PageNumber": 1}
    if sort:
        params["Sort"] = sort
    if expression:
        params["Expression"] = expression
    if fields:
        params["Fields"] = fields
    if expand:
        params["Expand"] = expand
    yield from client.iter_items(BALANCES_PATH, params=params)
