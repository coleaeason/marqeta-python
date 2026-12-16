from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment_card_response_model import PaymentCardResponseModel
from ...models.token_update_request import TokenUpdateRequest
from ...types import Response


def _get_kwargs(
    funding_source_token: str,
    *,
    body: TokenUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/fundingsources/paymentcard/{funding_source_token}".format(
            funding_source_token=quote(str(funding_source_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaymentCardResponseModel | None:
    if response.status_code == 200:
        response_200 = PaymentCardResponseModel.from_dict(response.json())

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
) -> Response[Any | PaymentCardResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: TokenUpdateRequest,
) -> Response[Any | PaymentCardResponseModel]:
    """Updates a specific payment card

    Args:
        funding_source_token (str):
        body (TokenUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaymentCardResponseModel]
    """

    kwargs = _get_kwargs(
        funding_source_token=funding_source_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: TokenUpdateRequest,
) -> Any | PaymentCardResponseModel | None:
    """Updates a specific payment card

    Args:
        funding_source_token (str):
        body (TokenUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaymentCardResponseModel
    """

    return sync_detailed(
        funding_source_token=funding_source_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: TokenUpdateRequest,
) -> Response[Any | PaymentCardResponseModel]:
    """Updates a specific payment card

    Args:
        funding_source_token (str):
        body (TokenUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaymentCardResponseModel]
    """

    kwargs = _get_kwargs(
        funding_source_token=funding_source_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: TokenUpdateRequest,
) -> Any | PaymentCardResponseModel | None:
    """Updates a specific payment card

    Args:
        funding_source_token (str):
        body (TokenUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaymentCardResponseModel
    """

    return (
        await asyncio_detailed(
            funding_source_token=funding_source_token,
            client=client,
            body=body,
        )
    ).parsed
