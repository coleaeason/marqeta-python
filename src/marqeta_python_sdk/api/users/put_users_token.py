from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.card_holder_model import CardHolderModel
from ...models.user_card_holder_update_model import UserCardHolderUpdateModel
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: UserCardHolderUpdateModel,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/users/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | CardHolderModel | None:
    if response.status_code == 200:
        response_200 = CardHolderModel.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CardHolderModel]:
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
    body: UserCardHolderUpdateModel,
) -> Response[Any | CardHolderModel]:
    """Update user

     To update a specific user resource, send a `PUT` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to update.

    To unlink a child user account from a parent account, pass a null value to the `parent_token` field
    of the child user resource.

    Args:
        token (str):
        body (UserCardHolderUpdateModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardHolderModel]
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
    client: AuthenticatedClient | Client,
    body: UserCardHolderUpdateModel,
) -> Any | CardHolderModel | None:
    """Update user

     To update a specific user resource, send a `PUT` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to update.

    To unlink a child user account from a parent account, pass a null value to the `parent_token` field
    of the child user resource.

    Args:
        token (str):
        body (UserCardHolderUpdateModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardHolderModel
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: UserCardHolderUpdateModel,
) -> Response[Any | CardHolderModel]:
    """Update user

     To update a specific user resource, send a `PUT` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to update.

    To unlink a child user account from a parent account, pass a null value to the `parent_token` field
    of the child user resource.

    Args:
        token (str):
        body (UserCardHolderUpdateModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardHolderModel]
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
    client: AuthenticatedClient | Client,
    body: UserCardHolderUpdateModel,
) -> Any | CardHolderModel | None:
    """Update user

     To update a specific user resource, send a `PUT` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to update.

    To unlink a child user account from a parent account, pass a null value to the `parent_token` field
    of the child user resource.

    Args:
        token (str):
        body (UserCardHolderUpdateModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardHolderModel
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
