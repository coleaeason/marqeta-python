from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_card_holder_response import UserCardHolderResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    fields: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["fields"] = fields

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UserCardHolderResponse | None:
    if response.status_code == 200:
        response_200 = UserCardHolderResponse.from_dict(response.json())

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
) -> Response[Any | UserCardHolderResponse]:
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
) -> Response[Any | UserCardHolderResponse]:
    r"""Retrieve user

     To retrieve a specific user, send a `GET` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to return.

    The `business_token` field is conditionally returned in the response (it cannot be set through the
    API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user
    has a parent or grandparent that is a business:

    [cols=\"1,1,1\"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        fields=fields,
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
) -> Any | UserCardHolderResponse | None:
    r"""Retrieve user

     To retrieve a specific user, send a `GET` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to return.

    The `business_token` field is conditionally returned in the response (it cannot be set through the
    API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user
    has a parent or grandparent that is a business:

    [cols=\"1,1,1\"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        fields=fields,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
) -> Response[Any | UserCardHolderResponse]:
    r"""Retrieve user

     To retrieve a specific user, send a `GET` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to return.

    The `business_token` field is conditionally returned in the response (it cannot be set through the
    API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user
    has a parent or grandparent that is a business:

    [cols=\"1,1,1\"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        fields=fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
) -> Any | UserCardHolderResponse | None:
    r"""Retrieve user

     To retrieve a specific user, send a `GET` request to the `/users/{token}` endpoint.
    Include the user `token` path parameter to specify the user to return.

    The `business_token` field is conditionally returned in the response (it cannot be set through the
    API).
    You can use this field in conjunction with the `parent_token` field to determine whether the user
    has a parent or grandparent that is a business:

    [cols=\"1,1,1\"]
    |===
    | parent_token | business_token | Description

    | Not populated
    | Not populated
    | User does not have a parent.

    | Populated
    | Not populated
    | User's parent is a user.

    | Populated; matches `business_token`
    | Populated; matches `parent_token`
    | User's parent is a business.

    | Populated; does not match `business_token`
    | Populated; does not match `parent_token`
    | User's parent is a user and their grandparent is a business.
    |===

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            fields=fields,
        )
    ).parsed
