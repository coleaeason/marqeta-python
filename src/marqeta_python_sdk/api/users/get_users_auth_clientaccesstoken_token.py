from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.client_access_token_response import ClientAccessTokenResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    application_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["application_token"] = application_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/auth/clientaccesstoken/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ClientAccessTokenResponse | None:
    if response.status_code == 200:
        response_200 = ClientAccessTokenResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ClientAccessTokenResponse]:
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
    application_token: str | Unset = UNSET,
) -> Response[Any | ClientAccessTokenResponse]:
    """Retrieve client access token

     To retrieve application and card information using a client access token, send a `GET` request to
    the `/users/auth/clientaccesstoken/{token}` endpoint.

    Args:
        token (str):
        application_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClientAccessTokenResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        application_token=application_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    application_token: str | Unset = UNSET,
) -> Any | ClientAccessTokenResponse | None:
    """Retrieve client access token

     To retrieve application and card information using a client access token, send a `GET` request to
    the `/users/auth/clientaccesstoken/{token}` endpoint.

    Args:
        token (str):
        application_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClientAccessTokenResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        application_token=application_token,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    application_token: str | Unset = UNSET,
) -> Response[Any | ClientAccessTokenResponse]:
    """Retrieve client access token

     To retrieve application and card information using a client access token, send a `GET` request to
    the `/users/auth/clientaccesstoken/{token}` endpoint.

    Args:
        token (str):
        application_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClientAccessTokenResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        application_token=application_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    application_token: str | Unset = UNSET,
) -> Any | ClientAccessTokenResponse | None:
    """Retrieve client access token

     To retrieve application and card information using a client access token, send a `GET` request to
    the `/users/auth/clientaccesstoken/{token}` endpoint.

    Args:
        token (str):
        application_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClientAccessTokenResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            application_token=application_token,
        )
    ).parsed
