from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.dispute_transition_req import DisputeTransitionReq
from ...models.dispute_transition_response import DisputeTransitionResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    dispute_token: str,
    *,
    body: DisputeTransitionReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/disputes/{dispute_token}/transitions".format(
            account_token=quote(str(account_token), safe=""),
            dispute_token=quote(str(dispute_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DisputeTransitionResponse | Error:
    if response.status_code == 201:
        response_201 = DisputeTransitionResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DisputeTransitionResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
    body: DisputeTransitionReq,
) -> Response[DisputeTransitionResponse | Error]:
    """Update account dispute

     Update the amount or status of a dispute on a credit account.

    Args:
        account_token (str):
        dispute_token (str):
        body (DisputeTransitionReq): Information about a transaction dispute update request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeTransitionResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        dispute_token=dispute_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
    body: DisputeTransitionReq,
) -> DisputeTransitionResponse | Error | None:
    """Update account dispute

     Update the amount or status of a dispute on a credit account.

    Args:
        account_token (str):
        dispute_token (str):
        body (DisputeTransitionReq): Information about a transaction dispute update request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeTransitionResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        dispute_token=dispute_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
    body: DisputeTransitionReq,
) -> Response[DisputeTransitionResponse | Error]:
    """Update account dispute

     Update the amount or status of a dispute on a credit account.

    Args:
        account_token (str):
        dispute_token (str):
        body (DisputeTransitionReq): Information about a transaction dispute update request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeTransitionResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        dispute_token=dispute_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
    body: DisputeTransitionReq,
) -> DisputeTransitionResponse | Error | None:
    """Update account dispute

     Update the amount or status of a dispute on a credit account.

    Args:
        account_token (str):
        dispute_token (str):
        body (DisputeTransitionReq): Information about a transaction dispute update request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeTransitionResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            dispute_token=dispute_token,
            client=client,
            body=body,
        )
    ).parsed
