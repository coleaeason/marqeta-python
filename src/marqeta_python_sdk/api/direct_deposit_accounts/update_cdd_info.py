from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.customer_due_diligence_response import CustomerDueDiligenceResponse
from ...models.customer_due_diligence_update_request import CustomerDueDiligenceUpdateRequest
from ...types import Response


def _get_kwargs(
    token: str,
    cddtoken: str,
    *,
    body: CustomerDueDiligenceUpdateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/depositaccounts/{token}/cdd/{cddtoken}".format(
            token=quote(str(token), safe=""),
            cddtoken=quote(str(cddtoken), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CustomerDueDiligenceResponse | None:
    if response.status_code == 200:
        response_200 = CustomerDueDiligenceResponse.from_dict(response.json())

        return response_200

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
) -> Response[Any | CustomerDueDiligenceResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    cddtoken: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomerDueDiligenceUpdateRequest,
) -> Response[Any | CustomerDueDiligenceResponse]:
    """Update CDD answers for Direct Deposit Account

    Args:
        token (str):
        cddtoken (str):
        body (CustomerDueDiligenceUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CustomerDueDiligenceResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        cddtoken=cddtoken,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    cddtoken: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomerDueDiligenceUpdateRequest,
) -> Any | CustomerDueDiligenceResponse | None:
    """Update CDD answers for Direct Deposit Account

    Args:
        token (str):
        cddtoken (str):
        body (CustomerDueDiligenceUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CustomerDueDiligenceResponse
    """

    return sync_detailed(
        token=token,
        cddtoken=cddtoken,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    cddtoken: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomerDueDiligenceUpdateRequest,
) -> Response[Any | CustomerDueDiligenceResponse]:
    """Update CDD answers for Direct Deposit Account

    Args:
        token (str):
        cddtoken (str):
        body (CustomerDueDiligenceUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CustomerDueDiligenceResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        cddtoken=cddtoken,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    cddtoken: str,
    *,
    client: AuthenticatedClient | Client,
    body: CustomerDueDiligenceUpdateRequest,
) -> Any | CustomerDueDiligenceResponse | None:
    """Update CDD answers for Direct Deposit Account

    Args:
        token (str):
        cddtoken (str):
        body (CustomerDueDiligenceUpdateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CustomerDueDiligenceResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            cddtoken=cddtoken,
            client=client,
            body=body,
        )
    ).parsed
