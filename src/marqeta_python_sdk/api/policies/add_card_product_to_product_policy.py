from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.policy_product_add_card_product_req import PolicyProductAddCardProductReq
from ...models.policy_product_response import PolicyProductResponse
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: PolicyProductAddCardProductReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/policies/products/{token}/cardproducts".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PolicyProductResponse:
    if response.status_code == 201:
        response_201 = PolicyProductResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PolicyProductResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyProductAddCardProductReq,
) -> Response[Error | PolicyProductResponse]:
    """Add card product to credit product policy

     Add a card product to an existing credit product policy. This endpoint allows the caller to add a
    card product even if the bundle is ACTIVE.

    Args:
        token (str):
        body (PolicyProductAddCardProductReq): Request to add a card product to a credit product
            policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyProductResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyProductAddCardProductReq,
) -> Error | PolicyProductResponse | None:
    """Add card product to credit product policy

     Add a card product to an existing credit product policy. This endpoint allows the caller to add a
    card product even if the bundle is ACTIVE.

    Args:
        token (str):
        body (PolicyProductAddCardProductReq): Request to add a card product to a credit product
            policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyProductResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyProductAddCardProductReq,
) -> Response[Error | PolicyProductResponse]:
    """Add card product to credit product policy

     Add a card product to an existing credit product policy. This endpoint allows the caller to add a
    card product even if the bundle is ACTIVE.

    Args:
        token (str):
        body (PolicyProductAddCardProductReq): Request to add a card product to a credit product
            policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyProductResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyProductAddCardProductReq,
) -> Error | PolicyProductResponse | None:
    """Add card product to credit product policy

     Add a card product to an existing credit product policy. This endpoint allows the caller to add a
    card product even if the bundle is ACTIVE.

    Args:
        token (str):
        body (PolicyProductAddCardProductReq): Request to add a card product to a credit product
            policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyProductResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
