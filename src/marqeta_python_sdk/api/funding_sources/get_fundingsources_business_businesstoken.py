from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.funding_account_list_response import FundingAccountListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    business_token: str,
    *,
    type_: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["type"] = type_

    params["fields"] = fields

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/fundingsources/business/{business_token}".format(
            business_token=quote(str(business_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | FundingAccountListResponse | None:
    if response.status_code == 200:
        response_200 = FundingAccountListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | FundingAccountListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    business_token: str,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Response[Any | FundingAccountListResponse]:
    """Lists all funding sources for a business

    Args:
        business_token (str):
        type_ (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FundingAccountListResponse]
    """

    kwargs = _get_kwargs(
        business_token=business_token,
        type_=type_,
        fields=fields,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    business_token: str,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Any | FundingAccountListResponse | None:
    """Lists all funding sources for a business

    Args:
        business_token (str):
        type_ (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FundingAccountListResponse
    """

    return sync_detailed(
        business_token=business_token,
        client=client,
        type_=type_,
        fields=fields,
    ).parsed


async def asyncio_detailed(
    business_token: str,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Response[Any | FundingAccountListResponse]:
    """Lists all funding sources for a business

    Args:
        business_token (str):
        type_ (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FundingAccountListResponse]
    """

    kwargs = _get_kwargs(
        business_token=business_token,
        type_=type_,
        fields=fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    business_token: str,
    *,
    client: AuthenticatedClient | Client,
    type_: str | Unset = UNSET,
    fields: str | Unset = UNSET,
) -> Any | FundingAccountListResponse | None:
    """Lists all funding sources for a business

    Args:
        business_token (str):
        type_ (str | Unset):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FundingAccountListResponse
    """

    return (
        await asyncio_detailed(
            business_token=business_token,
            client=client,
            type_=type_,
            fields=fields,
        )
    ).parsed
