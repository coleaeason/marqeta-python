from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_card_holder_list_response import UserCardHolderListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    parent_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/{parent_token}/children".format(
            parent_token=quote(str(parent_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UserCardHolderListResponse | None:
    if response.status_code == 200:
        response_200 = UserCardHolderListResponse.from_dict(response.json())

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
) -> Response[Any | UserCardHolderListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    parent_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | UserCardHolderListResponse]:
    r"""List user child accounts

     To retrieve users who are children of a parent user or business, send a `GET` request to the
    `/users/{parent_token}/children` endpoint.
    Include the parent's user or business token as a URL path parameter.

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
        parent_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderListResponse]
    """

    kwargs = _get_kwargs(
        parent_token=parent_token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    parent_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | UserCardHolderListResponse | None:
    r"""List user child accounts

     To retrieve users who are children of a parent user or business, send a `GET` request to the
    `/users/{parent_token}/children` endpoint.
    Include the parent's user or business token as a URL path parameter.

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
        parent_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderListResponse
    """

    return sync_detailed(
        parent_token=parent_token,
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    parent_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | UserCardHolderListResponse]:
    r"""List user child accounts

     To retrieve users who are children of a parent user or business, send a `GET` request to the
    `/users/{parent_token}/children` endpoint.
    Include the parent's user or business token as a URL path parameter.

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
        parent_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderListResponse]
    """

    kwargs = _get_kwargs(
        parent_token=parent_token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    parent_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | UserCardHolderListResponse | None:
    r"""List user child accounts

     To retrieve users who are children of a parent user or business, send a `GET` request to the
    `/users/{parent_token}/children` endpoint.
    Include the parent's user or business token as a URL path parameter.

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
        parent_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderListResponse
    """

    return (
        await asyncio_detailed(
            parent_token=parent_token,
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
