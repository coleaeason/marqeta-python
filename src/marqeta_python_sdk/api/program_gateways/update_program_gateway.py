from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.program_gateway_response import ProgramGatewayResponse
from ...models.program_gateway_update_req import ProgramGatewayUpdateReq
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: ProgramGatewayUpdateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/programgateways/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProgramGatewayResponse:
    if response.status_code == 200:
        response_200 = ProgramGatewayResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProgramGatewayResponse]:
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
    body: ProgramGatewayUpdateReq,
) -> Response[Error | ProgramGatewayResponse]:
    """Update Program Gateway

     Update an existing Credit Program Gateway.

    You may want to update a Program Gateway if you are switching it to active or inactive, updating the
    URL, username, or password, and more.

    Args:
        token (str):
        body (ProgramGatewayUpdateReq): Contains information relevant to updating a Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProgramGatewayResponse]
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
    body: ProgramGatewayUpdateReq,
) -> Error | ProgramGatewayResponse | None:
    """Update Program Gateway

     Update an existing Credit Program Gateway.

    You may want to update a Program Gateway if you are switching it to active or inactive, updating the
    URL, username, or password, and more.

    Args:
        token (str):
        body (ProgramGatewayUpdateReq): Contains information relevant to updating a Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProgramGatewayResponse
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
    body: ProgramGatewayUpdateReq,
) -> Response[Error | ProgramGatewayResponse]:
    """Update Program Gateway

     Update an existing Credit Program Gateway.

    You may want to update a Program Gateway if you are switching it to active or inactive, updating the
    URL, username, or password, and more.

    Args:
        token (str):
        body (ProgramGatewayUpdateReq): Contains information relevant to updating a Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProgramGatewayResponse]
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
    body: ProgramGatewayUpdateReq,
) -> Error | ProgramGatewayResponse | None:
    """Update Program Gateway

     Update an existing Credit Program Gateway.

    You may want to update a Program Gateway if you are switching it to active or inactive, updating the
    URL, username, or password, and more.

    Args:
        token (str):
        body (ProgramGatewayUpdateReq): Contains information relevant to updating a Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProgramGatewayResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
