from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.transaction_object import TransactionObject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    fields: str | Unset = UNSET,
    version: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["fields"] = fields

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transactions/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TransactionObject | None:
    if response.status_code == 200:
        response_200 = TransactionObject.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | TransactionObject]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Response[Any | TransactionObject]:
    """Retrieve transaction

     Retrieve a specific transaction.
    Include the `token` path parameter to identify the transaction.

    [NOTE]
    Transactions are not available in real time via this endpoint, and typically appear after 30
    seconds.
    On occasion, a transaction may require up to four hours to appear.

    Args:
        token (str):
        fields (str | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TransactionObject]
    """

    kwargs = _get_kwargs(
        token=token,
        fields=fields,
        version=version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Any | TransactionObject | None:
    """Retrieve transaction

     Retrieve a specific transaction.
    Include the `token` path parameter to identify the transaction.

    [NOTE]
    Transactions are not available in real time via this endpoint, and typically appear after 30
    seconds.
    On occasion, a transaction may require up to four hours to appear.

    Args:
        token (str):
        fields (str | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TransactionObject
    """

    return sync_detailed(
        token=token,
        client=client,
        fields=fields,
        version=version,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Response[Any | TransactionObject]:
    """Retrieve transaction

     Retrieve a specific transaction.
    Include the `token` path parameter to identify the transaction.

    [NOTE]
    Transactions are not available in real time via this endpoint, and typically appear after 30
    seconds.
    On occasion, a transaction may require up to four hours to appear.

    Args:
        token (str):
        fields (str | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TransactionObject]
    """

    kwargs = _get_kwargs(
        token=token,
        fields=fields,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Any | TransactionObject | None:
    """Retrieve transaction

     Retrieve a specific transaction.
    Include the `token` path parameter to identify the transaction.

    [NOTE]
    Transactions are not available in real time via this endpoint, and typically appear after 30
    seconds.
    On occasion, a transaction may require up to four hours to appear.

    Args:
        token (str):
        fields (str | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TransactionObject
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            fields=fields,
            version=version,
        )
    ).parsed
