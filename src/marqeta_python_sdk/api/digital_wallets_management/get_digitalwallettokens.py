from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.digital_wallet_token_list_response import DigitalWalletTokenListResponse
from ...models.get_digitalwallettokens_embed import GetDigitalwallettokensEmbed
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    pan_reference_id: str | Unset = UNSET,
    token_reference_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    token_type: str | Unset = UNSET,
    token_requestor_name: str | Unset = UNSET,
    state: str | Unset = UNSET,
    embed: GetDigitalwallettokensEmbed | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params["sort_by"] = sort_by

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["pan_reference_id"] = pan_reference_id

    params["token_reference_id"] = token_reference_id

    params["correlation_id"] = correlation_id

    params["token_type"] = token_type

    params["token_requestor_name"] = token_requestor_name

    params["state"] = state

    json_embed: str | Unset = UNSET
    if not isinstance(embed, Unset):
        json_embed = embed.value

    params["embed"] = json_embed

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallettokens",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DigitalWalletTokenListResponse | None:
    if response.status_code == 200:
        response_200 = DigitalWalletTokenListResponse.from_dict(response.json())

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
) -> Response[Any | DigitalWalletTokenListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    pan_reference_id: str | Unset = UNSET,
    token_reference_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    token_type: str | Unset = UNSET,
    token_requestor_name: str | Unset = UNSET,
    state: str | Unset = UNSET,
    embed: GetDigitalwallettokensEmbed | Unset = UNSET,
) -> Response[Any | DigitalWalletTokenListResponse]:
    """List digital wallet tokens

     Use this endpoint to retrieve a list of digital wallet tokens.

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.
        start_date (str | Unset):
        end_date (str | Unset):
        pan_reference_id (str | Unset):
        token_reference_id (str | Unset):
        correlation_id (str | Unset):
        token_type (str | Unset):
        token_requestor_name (str | Unset):
        state (str | Unset):
        embed (GetDigitalwallettokensEmbed | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        start_date=start_date,
        end_date=end_date,
        pan_reference_id=pan_reference_id,
        token_reference_id=token_reference_id,
        correlation_id=correlation_id,
        token_type=token_type,
        token_requestor_name=token_requestor_name,
        state=state,
        embed=embed,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    pan_reference_id: str | Unset = UNSET,
    token_reference_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    token_type: str | Unset = UNSET,
    token_requestor_name: str | Unset = UNSET,
    state: str | Unset = UNSET,
    embed: GetDigitalwallettokensEmbed | Unset = UNSET,
) -> Any | DigitalWalletTokenListResponse | None:
    """List digital wallet tokens

     Use this endpoint to retrieve a list of digital wallet tokens.

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.
        start_date (str | Unset):
        end_date (str | Unset):
        pan_reference_id (str | Unset):
        token_reference_id (str | Unset):
        correlation_id (str | Unset):
        token_type (str | Unset):
        token_requestor_name (str | Unset):
        state (str | Unset):
        embed (GetDigitalwallettokensEmbed | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        start_date=start_date,
        end_date=end_date,
        pan_reference_id=pan_reference_id,
        token_reference_id=token_reference_id,
        correlation_id=correlation_id,
        token_type=token_type,
        token_requestor_name=token_requestor_name,
        state=state,
        embed=embed,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    pan_reference_id: str | Unset = UNSET,
    token_reference_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    token_type: str | Unset = UNSET,
    token_requestor_name: str | Unset = UNSET,
    state: str | Unset = UNSET,
    embed: GetDigitalwallettokensEmbed | Unset = UNSET,
) -> Response[Any | DigitalWalletTokenListResponse]:
    """List digital wallet tokens

     Use this endpoint to retrieve a list of digital wallet tokens.

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.
        start_date (str | Unset):
        end_date (str | Unset):
        pan_reference_id (str | Unset):
        token_reference_id (str | Unset):
        correlation_id (str | Unset):
        token_type (str | Unset):
        token_requestor_name (str | Unset):
        state (str | Unset):
        embed (GetDigitalwallettokensEmbed | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        start_date=start_date,
        end_date=end_date,
        pan_reference_id=pan_reference_id,
        token_reference_id=token_reference_id,
        correlation_id=correlation_id,
        token_type=token_type,
        token_requestor_name=token_requestor_name,
        state=state,
        embed=embed,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-id",
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    pan_reference_id: str | Unset = UNSET,
    token_reference_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    token_type: str | Unset = UNSET,
    token_requestor_name: str | Unset = UNSET,
    state: str | Unset = UNSET,
    embed: GetDigitalwallettokensEmbed | Unset = UNSET,
) -> Any | DigitalWalletTokenListResponse | None:
    """List digital wallet tokens

     Use this endpoint to retrieve a list of digital wallet tokens.

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-id'.
        start_date (str | Unset):
        end_date (str | Unset):
        pan_reference_id (str | Unset):
        token_reference_id (str | Unset):
        correlation_id (str | Unset):
        token_type (str | Unset):
        token_requestor_name (str | Unset):
        state (str | Unset):
        embed (GetDigitalwallettokensEmbed | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
            start_date=start_date,
            end_date=end_date,
            pan_reference_id=pan_reference_id,
            token_reference_id=token_reference_id,
            correlation_id=correlation_id,
            token_type=token_type,
            token_requestor_name=token_requestor_name,
            state=state,
            embed=embed,
        )
    ).parsed
