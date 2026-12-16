from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.program_gateway_create_req import ProgramGatewayCreateReq
from ...models.program_gateway_response import ProgramGatewayResponse
from ...types import Response


def _get_kwargs(
    *,
    body: ProgramGatewayCreateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/programgateways",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ProgramGatewayResponse:
    if response.status_code == 201:
        response_201 = ProgramGatewayResponse.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: ProgramGatewayCreateReq,
) -> Response[Error | ProgramGatewayResponse]:
    """Create Program Gateway

     Create a new Credit Program Gateway.

    Use this endpoint to configure your Program Gateway to receive gateway requests from Marqeta's
    credit platform.
    You can create multiple Program Gateways, but only one can be active per credit program.

    [NOTE]
    To create a Program Gateway, you must have consumer or admin credentials.

    Args:
        body (ProgramGatewayCreateReq): Contains information relevant to creating a Credit Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProgramGatewayResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ProgramGatewayCreateReq,
) -> Error | ProgramGatewayResponse | None:
    """Create Program Gateway

     Create a new Credit Program Gateway.

    Use this endpoint to configure your Program Gateway to receive gateway requests from Marqeta's
    credit platform.
    You can create multiple Program Gateways, but only one can be active per credit program.

    [NOTE]
    To create a Program Gateway, you must have consumer or admin credentials.

    Args:
        body (ProgramGatewayCreateReq): Contains information relevant to creating a Credit Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProgramGatewayResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ProgramGatewayCreateReq,
) -> Response[Error | ProgramGatewayResponse]:
    """Create Program Gateway

     Create a new Credit Program Gateway.

    Use this endpoint to configure your Program Gateway to receive gateway requests from Marqeta's
    credit platform.
    You can create multiple Program Gateways, but only one can be active per credit program.

    [NOTE]
    To create a Program Gateway, you must have consumer or admin credentials.

    Args:
        body (ProgramGatewayCreateReq): Contains information relevant to creating a Credit Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProgramGatewayResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ProgramGatewayCreateReq,
) -> Error | ProgramGatewayResponse | None:
    """Create Program Gateway

     Create a new Credit Program Gateway.

    Use this endpoint to configure your Program Gateway to receive gateway requests from Marqeta's
    credit platform.
    You can create multiple Program Gateways, but only one can be active per credit program.

    [NOTE]
    To create a Program Gateway, you must have consumer or admin credentials.

    Args:
        body (ProgramGatewayCreateReq): Contains information relevant to creating a Credit Program
            Gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProgramGatewayResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
