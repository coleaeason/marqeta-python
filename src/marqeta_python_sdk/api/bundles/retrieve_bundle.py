from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bundle_response import BundleResponse
from ...models.error import Error
from ...models.policy_type import PolicyType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    expand_objects: list[PolicyType] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_expand_objects: list[str] | Unset = UNSET
    if not isinstance(expand_objects, Unset):
        json_expand_objects = []
        for expand_objects_item_data in expand_objects:
            expand_objects_item = expand_objects_item_data.value
            json_expand_objects.append(expand_objects_item)

    params["expand_objects"] = json_expand_objects

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/bundles/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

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
    expand_objects: list[PolicyType] | Unset = UNSET,
) -> Response[BundleResponse | Error]:
    """Retrieve bundle

     Retrieve a specific bundle.

    Args:
        token (str):
        expand_objects (list[PolicyType] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleResponse | Error]
    """

    kwargs = _get_kwargs(
        token=token,
        expand_objects=expand_objects,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient,
    expand_objects: list[PolicyType] | Unset = UNSET,
) -> BundleResponse | Error | None:
    """Retrieve bundle

     Retrieve a specific bundle.

    Args:
        token (str):
        expand_objects (list[PolicyType] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleResponse | Error
    """

    return sync_detailed(
        token=token,
        client=client,
        expand_objects=expand_objects,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    expand_objects: list[PolicyType] | Unset = UNSET,
) -> Response[BundleResponse | Error]:
    """Retrieve bundle

     Retrieve a specific bundle.

    Args:
        token (str):
        expand_objects (list[PolicyType] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleResponse | Error]
    """

    kwargs = _get_kwargs(
        token=token,
        expand_objects=expand_objects,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient,
    expand_objects: list[PolicyType] | Unset = UNSET,
) -> BundleResponse | Error | None:
    """Retrieve bundle

     Retrieve a specific bundle.

    Args:
        token (str):
        expand_objects (list[PolicyType] | Unset):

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
            expand_objects=expand_objects,
        )
    ).parsed
