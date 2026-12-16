from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deposit_account_response import DepositAccountResponse
from ...models.deposit_account_update_request import DepositAccountUpdateRequest
from ...types import Response


def _get_kwargs(
    user_or_business_token: str,
    *,
    body: DepositAccountUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/directdeposits/accounts/{user_or_business_token}".format(
            user_or_business_token=quote(str(user_or_business_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DepositAccountResponse | None:
    if response.status_code == 200:
        response_200 = DepositAccountResponse.from_dict(response.json())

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
) -> Response[Any | DepositAccountResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: DepositAccountUpdateRequest,
) -> Response[Any | DepositAccountResponse]:
    """Updates a specific direct deposit account

    Args:
        user_or_business_token (str):
        body (DepositAccountUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DepositAccountResponse]
    """

    kwargs = _get_kwargs(
        user_or_business_token=user_or_business_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: DepositAccountUpdateRequest,
) -> Any | DepositAccountResponse | None:
    """Updates a specific direct deposit account

    Args:
        user_or_business_token (str):
        body (DepositAccountUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DepositAccountResponse
    """

    return sync_detailed(
        user_or_business_token=user_or_business_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: DepositAccountUpdateRequest,
) -> Response[Any | DepositAccountResponse]:
    """Updates a specific direct deposit account

    Args:
        user_or_business_token (str):
        body (DepositAccountUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DepositAccountResponse]
    """

    kwargs = _get_kwargs(
        user_or_business_token=user_or_business_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: DepositAccountUpdateRequest,
) -> Any | DepositAccountResponse | None:
    """Updates a specific direct deposit account

    Args:
        user_or_business_token (str):
        body (DepositAccountUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DepositAccountResponse
    """

    return (
        await asyncio_detailed(
            user_or_business_token=user_or_business_token,
            client=client,
            body=body,
        )
    ).parsed
