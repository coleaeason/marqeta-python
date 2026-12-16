from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.success import Success
from ...types import Response


def _get_kwargs(
    short_code: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/replayfailedstatements/{short_code}".format(
            short_code=quote(str(short_code), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Success:
    if response.status_code == 200:
        response_200 = Success.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Success]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    short_code: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | Success]:
    """Replays all failed statements by short code from statement error processing table

     Replays all failed statements by short code from statement error processing table

    Args:
        short_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Success]
    """

    kwargs = _get_kwargs(
        short_code=short_code,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    short_code: str,
    *,
    client: AuthenticatedClient,
) -> Error | Success | None:
    """Replays all failed statements by short code from statement error processing table

     Replays all failed statements by short code from statement error processing table

    Args:
        short_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Success
    """

    return sync_detailed(
        short_code=short_code,
        client=client,
    ).parsed


async def asyncio_detailed(
    short_code: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | Success]:
    """Replays all failed statements by short code from statement error processing table

     Replays all failed statements by short code from statement error processing table

    Args:
        short_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Success]
    """

    kwargs = _get_kwargs(
        short_code=short_code,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    short_code: str,
    *,
    client: AuthenticatedClient,
) -> Error | Success | None:
    """Replays all failed statements by short code from statement error processing table

     Replays all failed statements by short code from statement error processing table

    Args:
        short_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Success
    """

    return (
        await asyncio_detailed(
            short_code=short_code,
            client=client,
        )
    ).parsed
