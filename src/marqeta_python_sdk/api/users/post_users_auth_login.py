from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.login_request_model import LoginRequestModel
from ...models.login_response_model import LoginResponseModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: LoginRequestModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/auth/login",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | LoginResponseModel | None:
    if response.status_code == 204:
        response_204 = LoginResponseModel.from_dict(response.json())

        return response_204

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | LoginResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: LoginRequestModel | Unset = UNSET,
) -> Response[Any | LoginResponseModel]:
    r"""Log in user

     To log in a user and return a user access token, send a `POST` request to the `/users/auth/login`
    endpoint and include the user details in link:http://www.json.org/[JSON, window=\"_blank\"] format
    in the body of the request.

    [TIP]
    To check a user's credentials without logging out the user, call the `/users/auth/onetime` endpoint.

    Args:
        body (LoginRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LoginResponseModel]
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
    body: LoginRequestModel | Unset = UNSET,
) -> Any | LoginResponseModel | None:
    r"""Log in user

     To log in a user and return a user access token, send a `POST` request to the `/users/auth/login`
    endpoint and include the user details in link:http://www.json.org/[JSON, window=\"_blank\"] format
    in the body of the request.

    [TIP]
    To check a user's credentials without logging out the user, call the `/users/auth/onetime` endpoint.

    Args:
        body (LoginRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LoginResponseModel
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: LoginRequestModel | Unset = UNSET,
) -> Response[Any | LoginResponseModel]:
    r"""Log in user

     To log in a user and return a user access token, send a `POST` request to the `/users/auth/login`
    endpoint and include the user details in link:http://www.json.org/[JSON, window=\"_blank\"] format
    in the body of the request.

    [TIP]
    To check a user's credentials without logging out the user, call the `/users/auth/onetime` endpoint.

    Args:
        body (LoginRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LoginResponseModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: LoginRequestModel | Unset = UNSET,
) -> Any | LoginResponseModel | None:
    r"""Log in user

     To log in a user and return a user access token, send a `POST` request to the `/users/auth/login`
    endpoint and include the user details in link:http://www.json.org/[JSON, window=\"_blank\"] format
    in the body of the request.

    [TIP]
    To check a user's credentials without logging out the user, call the `/users/auth/onetime` endpoint.

    Args:
        body (LoginRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LoginResponseModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
