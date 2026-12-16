from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bundle_transition_req import BundleTransitionReq
from ...models.bundle_transition_response import BundleTransitionResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: BundleTransitionReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/bundles/{token}/transitions".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BundleTransitionResponse | Error:
    if response.status_code == 201:
        response_201 = BundleTransitionResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BundleTransitionResponse | Error]:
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
    body: BundleTransitionReq,
) -> Response[BundleTransitionResponse | Error]:
    """Transition a bundle

     Transition the status of a specific bundle.

    Args:
        token (str):
        body (BundleTransitionReq): Contains information on a bundle transition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleTransitionResponse | Error]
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
    body: BundleTransitionReq,
) -> BundleTransitionResponse | Error | None:
    """Transition a bundle

     Transition the status of a specific bundle.

    Args:
        token (str):
        body (BundleTransitionReq): Contains information on a bundle transition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleTransitionResponse | Error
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
    body: BundleTransitionReq,
) -> Response[BundleTransitionResponse | Error]:
    """Transition a bundle

     Transition the status of a specific bundle.

    Args:
        token (str):
        body (BundleTransitionReq): Contains information on a bundle transition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleTransitionResponse | Error]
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
    body: BundleTransitionReq,
) -> BundleTransitionResponse | Error | None:
    """Transition a bundle

     Transition the status of a specific bundle.

    Args:
        token (str):
        body (BundleTransitionReq): Contains information on a bundle transition.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleTransitionResponse | Error
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
