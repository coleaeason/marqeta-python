from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bundle_response import BundleResponse
from ...models.bundle_update_req import BundleUpdateReq
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: BundleUpdateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/bundles/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BundleResponse | Error:
    if response.status_code == 200:
        response_200 = BundleResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BundleResponse | Error]:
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
    body: BundleUpdateReq,
) -> Response[BundleResponse | Error]:
    """Update bundle

     Update a specific bundle that is not `ACTIVE` or `ARCHIVED`.
    Bundles are created in a `DRAFT` state, and are still modifiable at this point.
    Using the transitions endpoint, a bundle can be transitioned from `DRAFT`, to `ACTIVE`.
    Once a bundle is active, it cannot be modified.

    Args:
        token (str):
        body (BundleUpdateReq): Specifies bundles for a credit program.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleResponse | Error]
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
    body: BundleUpdateReq,
) -> BundleResponse | Error | None:
    """Update bundle

     Update a specific bundle that is not `ACTIVE` or `ARCHIVED`.
    Bundles are created in a `DRAFT` state, and are still modifiable at this point.
    Using the transitions endpoint, a bundle can be transitioned from `DRAFT`, to `ACTIVE`.
    Once a bundle is active, it cannot be modified.

    Args:
        token (str):
        body (BundleUpdateReq): Specifies bundles for a credit program.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleResponse | Error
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
    body: BundleUpdateReq,
) -> Response[BundleResponse | Error]:
    """Update bundle

     Update a specific bundle that is not `ACTIVE` or `ARCHIVED`.
    Bundles are created in a `DRAFT` state, and are still modifiable at this point.
    Using the transitions endpoint, a bundle can be transitioned from `DRAFT`, to `ACTIVE`.
    Once a bundle is active, it cannot be modified.

    Args:
        token (str):
        body (BundleUpdateReq): Specifies bundles for a credit program.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleResponse | Error]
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
    body: BundleUpdateReq,
) -> BundleResponse | Error | None:
    """Update bundle

     Update a specific bundle that is not `ACTIVE` or `ARCHIVED`.
    Bundles are created in a `DRAFT` state, and are still modifiable at this point.
    Using the transitions endpoint, a bundle can be transitioned from `DRAFT`, to `ACTIVE`.
    Once a bundle is active, it cannot be modified.

    Args:
        token (str):
        body (BundleUpdateReq): Specifies bundles for a credit program.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleResponse | Error
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
