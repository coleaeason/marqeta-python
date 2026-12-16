from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reset_user_password_email_model import ResetUserPasswordEmailModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ResetUserPasswordEmailModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/auth/resetpassword",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 500:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResetUserPasswordEmailModel | Unset = UNSET,
) -> Response[Any]:
    r"""Request user password reset token

     Use this endpoint to generate a password reset token for a user.
    Send a `POST` request to the `/users/auth/resetpassword` endpoint and include the user's email
    address in link:http://www.json.org/[JSON, window=\"_blank\"] format in the body of the request.
    This request generates and sends an email message containing the `user_token` and
    `password_reset_token` to the user's email address.
    You must customize the email message with a link that passes the `user_token` and
    `password_reset_token` to a web page where a subsequent request updates the password.

    A successful request returns an empty response body with a response code of `204 No Content`.

    Args:
        body (ResetUserPasswordEmailModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResetUserPasswordEmailModel | Unset = UNSET,
) -> Response[Any]:
    r"""Request user password reset token

     Use this endpoint to generate a password reset token for a user.
    Send a `POST` request to the `/users/auth/resetpassword` endpoint and include the user's email
    address in link:http://www.json.org/[JSON, window=\"_blank\"] format in the body of the request.
    This request generates and sends an email message containing the `user_token` and
    `password_reset_token` to the user's email address.
    You must customize the email message with a link that passes the `user_token` and
    `password_reset_token` to a web page where a subsequent request updates the password.

    A successful request returns an empty response body with a response code of `204 No Content`.

    Args:
        body (ResetUserPasswordEmailModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
