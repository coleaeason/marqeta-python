from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.digital_wallet_token_transition_list_response import DigitalWalletTokenTransitionListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallettokentransitions/digitalwallettoken/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DigitalWalletTokenTransitionListResponse | None:
    if response.status_code == 200:
        response_200 = DigitalWalletTokenTransitionListResponse.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DigitalWalletTokenTransitionListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
) -> Response[Any | DigitalWalletTokenTransitionListResponse]:
    """List transitions for digital wallet token

     Use this endpoint to return an array of all transitions for a particular digital wallet token.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenTransitionListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
) -> Any | DigitalWalletTokenTransitionListResponse | None:
    """List transitions for digital wallet token

     Use this endpoint to return an array of all transitions for a particular digital wallet token.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenTransitionListResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
) -> Response[Any | DigitalWalletTokenTransitionListResponse]:
    """List transitions for digital wallet token

     Use this endpoint to return an array of all transitions for a particular digital wallet token.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenTransitionListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
) -> Any | DigitalWalletTokenTransitionListResponse | None:
    """List transitions for digital wallet token

     Use this endpoint to return an array of all transitions for a particular digital wallet token.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, pagination>>, and <</core-api/sorting-and-pagination, sorting>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenTransitionListResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
