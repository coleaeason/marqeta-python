from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gpa_returns import GpaReturns
from ...types import Response


def _get_kwargs(
    unload_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/gpaorders/unloads/{unload_token}".format(
            unload_token=quote(str(unload_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | GpaReturns | None:
    if response.status_code == 200:
        response_200 = GpaReturns.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | GpaReturns]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    unload_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | GpaReturns]:
    """Returns a specific GPA return

    Args:
        unload_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GpaReturns]
    """

    kwargs = _get_kwargs(
        unload_token=unload_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unload_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GpaReturns | None:
    """Returns a specific GPA return

    Args:
        unload_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GpaReturns
    """

    return sync_detailed(
        unload_token=unload_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    unload_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | GpaReturns]:
    """Returns a specific GPA return

    Args:
        unload_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GpaReturns]
    """

    kwargs = _get_kwargs(
        unload_token=unload_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unload_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GpaReturns | None:
    """Returns a specific GPA return

    Args:
        unload_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GpaReturns
    """

    return (
        await asyncio_detailed(
            unload_token=unload_token,
            client=client,
        )
    ).parsed
