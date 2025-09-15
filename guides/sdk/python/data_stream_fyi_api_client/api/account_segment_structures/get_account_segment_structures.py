from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.account_segment_structure_paged_result import AccountSegmentStructurePagedResult
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    sort: Union[Unset, str] = UNSET,
    expression: Union[Unset, str] = UNSET,
    page_size: int,
    page_number: int,
    fields: Union[Unset, str] = UNSET,
    expand: Union[Unset, str] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["Sort"] = sort

    params["Expression"] = expression

    params["PageSize"] = page_size

    params["PageNumber"] = page_number

    params["Fields"] = fields

    params["Expand"] = expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/account-segment-structures",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[AccountSegmentStructurePagedResult, Any]]:
    if response.status_code == 200:
        response_200 = AccountSegmentStructurePagedResult.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[AccountSegmentStructurePagedResult, Any]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    sort: Union[Unset, str] = UNSET,
    expression: Union[Unset, str] = UNSET,
    page_size: int,
    page_number: int,
    fields: Union[Unset, str] = UNSET,
    expand: Union[Unset, str] = UNSET,

) -> Response[Union[AccountSegmentStructurePagedResult, Any]]:
    """ Query account segment structures using IQueryStore

     Query account segment structures using comprehensive query options (filtering, sorting, paging,
    field selection)

    Args:
        sort (Union[Unset, str]):
        expression (Union[Unset, str]):
        page_size (int):
        page_number (int):
        fields (Union[Unset, str]):
        expand (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AccountSegmentStructurePagedResult, Any]]
     """


    kwargs = _get_kwargs(
        sort=sort,
expression=expression,
page_size=page_size,
page_number=page_number,
fields=fields,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    sort: Union[Unset, str] = UNSET,
    expression: Union[Unset, str] = UNSET,
    page_size: int,
    page_number: int,
    fields: Union[Unset, str] = UNSET,
    expand: Union[Unset, str] = UNSET,

) -> Optional[Union[AccountSegmentStructurePagedResult, Any]]:
    """ Query account segment structures using IQueryStore

     Query account segment structures using comprehensive query options (filtering, sorting, paging,
    field selection)

    Args:
        sort (Union[Unset, str]):
        expression (Union[Unset, str]):
        page_size (int):
        page_number (int):
        fields (Union[Unset, str]):
        expand (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AccountSegmentStructurePagedResult, Any]
     """


    return sync_detailed(
        client=client,
sort=sort,
expression=expression,
page_size=page_size,
page_number=page_number,
fields=fields,
expand=expand,

    ).parsed

async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    sort: Union[Unset, str] = UNSET,
    expression: Union[Unset, str] = UNSET,
    page_size: int,
    page_number: int,
    fields: Union[Unset, str] = UNSET,
    expand: Union[Unset, str] = UNSET,

) -> Response[Union[AccountSegmentStructurePagedResult, Any]]:
    """ Query account segment structures using IQueryStore

     Query account segment structures using comprehensive query options (filtering, sorting, paging,
    field selection)

    Args:
        sort (Union[Unset, str]):
        expression (Union[Unset, str]):
        page_size (int):
        page_number (int):
        fields (Union[Unset, str]):
        expand (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AccountSegmentStructurePagedResult, Any]]
     """


    kwargs = _get_kwargs(
        sort=sort,
expression=expression,
page_size=page_size,
page_number=page_number,
fields=fields,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    sort: Union[Unset, str] = UNSET,
    expression: Union[Unset, str] = UNSET,
    page_size: int,
    page_number: int,
    fields: Union[Unset, str] = UNSET,
    expand: Union[Unset, str] = UNSET,

) -> Optional[Union[AccountSegmentStructurePagedResult, Any]]:
    """ Query account segment structures using IQueryStore

     Query account segment structures using comprehensive query options (filtering, sorting, paging,
    field selection)

    Args:
        sort (Union[Unset, str]):
        expression (Union[Unset, str]):
        page_size (int):
        page_number (int):
        fields (Union[Unset, str]):
        expand (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AccountSegmentStructurePagedResult, Any]
     """


    return (await asyncio_detailed(
        client=client,
sort=sort,
expression=expression,
page_size=page_size,
page_number=page_number,
fields=fields,
expand=expand,

    )).parsed
