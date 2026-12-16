from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_card_holder_list_response import UserCardHolderListResponse
from ...models.user_card_holder_search_model import UserCardHolderSearchModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: UserCardHolderSearchModel | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["search_type"] = search_type

    params["fields"] = fields

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/lookup",
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    *,
    client: AuthenticatedClient | Client,
    body: UserCardHolderSearchModel | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | UserCardHolderListResponse]:
    """Search users

     To search for one or more users, send a `POST` request to the `/users/lookup` endpoint.
    Include in the message body any parameters by which you want to query.
    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        body (UserCardHolderSearchModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        count=count,
        start_index=start_index,
        search_type=search_type,
        fields=fields,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: UserCardHolderSearchModel | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | UserCardHolderListResponse | None:
    """Search users

     To search for one or more users, send a `POST` request to the `/users/lookup` endpoint.
    Include in the message body any parameters by which you want to query.
    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        body (UserCardHolderSearchModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderListResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        count=count,
        start_index=start_index,
        search_type=search_type,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UserCardHolderSearchModel | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | UserCardHolderListResponse]:
    """Search users

     To search for one or more users, send a `POST` request to the `/users/lookup` endpoint.
    Include in the message body any parameters by which you want to query.
    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        body (UserCardHolderSearchModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        count=count,
        start_index=start_index,
        search_type=search_type,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UserCardHolderSearchModel | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | UserCardHolderListResponse | None:
    """Search users

     To search for one or more users, send a `POST` request to the `/users/lookup` endpoint.
    Include in the message body any parameters by which you want to query.
    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        body (UserCardHolderSearchModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            count=count,
            start_index=start_index,
            search_type=search_type,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
