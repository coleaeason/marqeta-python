from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.access_token_response import AccessTokenResponse
from ...models.one_time_request_model import OneTimeRequestModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: OneTimeRequestModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/auth/onetime",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccessTokenResponse | Any | None:
    if response.status_code == 201:
        response_201 = AccessTokenResponse.from_dict(response.json())

        return response_201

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
) -> Response[AccessTokenResponse | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OneTimeRequestModel | Unset = UNSET,
) -> Response[AccessTokenResponse | Any]:
    r"""Create single-use token

     This endpoint returns a single-use access token.
    This type of token authorizes a single request to access API endpoints and data associated with a
    particular user.
    A single-use access token differs from a user access token (as returned by `POST`
    `/users/auth/login`) only in the number of times it can be used.

    To return a single-use access token, send a `POST` request to the `/users/auth/onetime` endpoint.
    Provide one of these sets of input data:

    * *Case #1* – Application token and user access token
    * *Case #2* – Application token, admin access token, and user token
    * *Case #3* – Application token, user's Marqeta password, and user's email address

    In each case, provide the application token as the HTTP Basic Authentication username in the request
    header's Authorization field.
    When applicable, provide the user access token or admin access token as the HTTP Basic
    Authentication password.
    When applicable, provide the user token or user's Marqeta password and email address in
    link:http://www.json.org/[JSON, window=\"_blank\"] format in the request body.

    Before instantiating an embedded Marqeta widget, call this endpoint to obtain the single-use access
    token required as input (cases #1 and #2).

    This endpoint is also useful when you want to check a user's credentials before performing a
    sensitive operation without having to log out the user (case #3).

    [NOTE]
    Calling this endpoint and returning a single-use access token does not invalidate the user's current
    user access token.

    Args:
        body (OneTimeRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessTokenResponse | Any]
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
    body: OneTimeRequestModel | Unset = UNSET,
) -> AccessTokenResponse | Any | None:
    r"""Create single-use token

     This endpoint returns a single-use access token.
    This type of token authorizes a single request to access API endpoints and data associated with a
    particular user.
    A single-use access token differs from a user access token (as returned by `POST`
    `/users/auth/login`) only in the number of times it can be used.

    To return a single-use access token, send a `POST` request to the `/users/auth/onetime` endpoint.
    Provide one of these sets of input data:

    * *Case #1* – Application token and user access token
    * *Case #2* – Application token, admin access token, and user token
    * *Case #3* – Application token, user's Marqeta password, and user's email address

    In each case, provide the application token as the HTTP Basic Authentication username in the request
    header's Authorization field.
    When applicable, provide the user access token or admin access token as the HTTP Basic
    Authentication password.
    When applicable, provide the user token or user's Marqeta password and email address in
    link:http://www.json.org/[JSON, window=\"_blank\"] format in the request body.

    Before instantiating an embedded Marqeta widget, call this endpoint to obtain the single-use access
    token required as input (cases #1 and #2).

    This endpoint is also useful when you want to check a user's credentials before performing a
    sensitive operation without having to log out the user (case #3).

    [NOTE]
    Calling this endpoint and returning a single-use access token does not invalidate the user's current
    user access token.

    Args:
        body (OneTimeRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessTokenResponse | Any
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OneTimeRequestModel | Unset = UNSET,
) -> Response[AccessTokenResponse | Any]:
    r"""Create single-use token

     This endpoint returns a single-use access token.
    This type of token authorizes a single request to access API endpoints and data associated with a
    particular user.
    A single-use access token differs from a user access token (as returned by `POST`
    `/users/auth/login`) only in the number of times it can be used.

    To return a single-use access token, send a `POST` request to the `/users/auth/onetime` endpoint.
    Provide one of these sets of input data:

    * *Case #1* – Application token and user access token
    * *Case #2* – Application token, admin access token, and user token
    * *Case #3* – Application token, user's Marqeta password, and user's email address

    In each case, provide the application token as the HTTP Basic Authentication username in the request
    header's Authorization field.
    When applicable, provide the user access token or admin access token as the HTTP Basic
    Authentication password.
    When applicable, provide the user token or user's Marqeta password and email address in
    link:http://www.json.org/[JSON, window=\"_blank\"] format in the request body.

    Before instantiating an embedded Marqeta widget, call this endpoint to obtain the single-use access
    token required as input (cases #1 and #2).

    This endpoint is also useful when you want to check a user's credentials before performing a
    sensitive operation without having to log out the user (case #3).

    [NOTE]
    Calling this endpoint and returning a single-use access token does not invalidate the user's current
    user access token.

    Args:
        body (OneTimeRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessTokenResponse | Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OneTimeRequestModel | Unset = UNSET,
) -> AccessTokenResponse | Any | None:
    r"""Create single-use token

     This endpoint returns a single-use access token.
    This type of token authorizes a single request to access API endpoints and data associated with a
    particular user.
    A single-use access token differs from a user access token (as returned by `POST`
    `/users/auth/login`) only in the number of times it can be used.

    To return a single-use access token, send a `POST` request to the `/users/auth/onetime` endpoint.
    Provide one of these sets of input data:

    * *Case #1* – Application token and user access token
    * *Case #2* – Application token, admin access token, and user token
    * *Case #3* – Application token, user's Marqeta password, and user's email address

    In each case, provide the application token as the HTTP Basic Authentication username in the request
    header's Authorization field.
    When applicable, provide the user access token or admin access token as the HTTP Basic
    Authentication password.
    When applicable, provide the user token or user's Marqeta password and email address in
    link:http://www.json.org/[JSON, window=\"_blank\"] format in the request body.

    Before instantiating an embedded Marqeta widget, call this endpoint to obtain the single-use access
    token required as input (cases #1 and #2).

    This endpoint is also useful when you want to check a user's credentials before performing a
    sensitive operation without having to log out the user (case #3).

    [NOTE]
    Calling this endpoint and returning a single-use access token does not invalidate the user's current
    user access token.

    Args:
        body (OneTimeRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessTokenResponse | Any
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
