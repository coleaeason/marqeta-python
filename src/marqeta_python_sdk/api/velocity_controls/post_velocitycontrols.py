from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.velocity_control_request import VelocityControlRequest
from ...models.velocity_control_response import VelocityControlResponse
from ...types import Response


def _get_kwargs(
    *,
    body: VelocityControlRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/velocitycontrols",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | VelocityControlResponse | None:
    if response.status_code == 201:
        response_201 = VelocityControlResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | VelocityControlResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VelocityControlRequest,
) -> Response[Any | VelocityControlResponse]:
    """Create velocity control

     Limits how much and how frequently a user can spend funds.
    If multiple velocity controls apply to the same user, the user cannot exceed any of the defined
    spending limits.

    [TIP]
    You can create program-level controls in the sandbox environment.
    However, you must work with your Marqeta representative to create program-level controls in a
    production environment.

    Args:
        body (VelocityControlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VelocityControlResponse]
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
    client: AuthenticatedClient | Client,
    body: VelocityControlRequest,
) -> Any | VelocityControlResponse | None:
    """Create velocity control

     Limits how much and how frequently a user can spend funds.
    If multiple velocity controls apply to the same user, the user cannot exceed any of the defined
    spending limits.

    [TIP]
    You can create program-level controls in the sandbox environment.
    However, you must work with your Marqeta representative to create program-level controls in a
    production environment.

    Args:
        body (VelocityControlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VelocityControlResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VelocityControlRequest,
) -> Response[Any | VelocityControlResponse]:
    """Create velocity control

     Limits how much and how frequently a user can spend funds.
    If multiple velocity controls apply to the same user, the user cannot exceed any of the defined
    spending limits.

    [TIP]
    You can create program-level controls in the sandbox environment.
    However, you must work with your Marqeta representative to create program-level controls in a
    production environment.

    Args:
        body (VelocityControlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VelocityControlResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: VelocityControlRequest,
) -> Any | VelocityControlResponse | None:
    """Create velocity control

     Limits how much and how frequently a user can spend funds.
    If multiple velocity controls apply to the same user, the user cannot exceed any of the defined
    spending limits.

    [TIP]
    You can create program-level controls in the sandbox environment.
    However, you must work with your Marqeta representative to create program-level controls in a
    production environment.

    Args:
        body (VelocityControlRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VelocityControlResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
