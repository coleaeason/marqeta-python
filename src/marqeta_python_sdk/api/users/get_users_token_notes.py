from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.card_holder_note_list_response import CardHolderNoteListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    start_index: int | Unset = 0,
    count: int | Unset = 5,
    created_by: str | Unset = UNSET,
    created_by_user_role: str | Unset = UNSET,
    include_private: bool | Unset = UNSET,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["start_index"] = start_index

    params["count"] = count

    params["created_by"] = created_by

    params["created_by_user_role"] = created_by_user_role

    params["include_private"] = include_private

    params["search_type"] = search_type

    params["fields"] = fields

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/{token}/notes".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CardHolderNoteListResponse | None:
    if response.status_code == 200:
        response_200 = CardHolderNoteListResponse.from_dict(response.json())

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
) -> Response[Any | CardHolderNoteListResponse]:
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
    start_index: int | Unset = 0,
    count: int | Unset = 5,
    created_by: str | Unset = UNSET,
    created_by_user_role: str | Unset = UNSET,
    include_private: bool | Unset = UNSET,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | CardHolderNoteListResponse]:
    """Lists cardholder notes

    Args:
        token (str):
        start_index (int | Unset):  Default: 0.
        count (int | Unset):  Default: 5.
        created_by (str | Unset):
        created_by_user_role (str | Unset):
        include_private (bool | Unset):
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardHolderNoteListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        start_index=start_index,
        count=count,
        created_by=created_by,
        created_by_user_role=created_by_user_role,
        include_private=include_private,
        search_type=search_type,
        fields=fields,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    start_index: int | Unset = 0,
    count: int | Unset = 5,
    created_by: str | Unset = UNSET,
    created_by_user_role: str | Unset = UNSET,
    include_private: bool | Unset = UNSET,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | CardHolderNoteListResponse | None:
    """Lists cardholder notes

    Args:
        token (str):
        start_index (int | Unset):  Default: 0.
        count (int | Unset):  Default: 5.
        created_by (str | Unset):
        created_by_user_role (str | Unset):
        include_private (bool | Unset):
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardHolderNoteListResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        start_index=start_index,
        count=count,
        created_by=created_by,
        created_by_user_role=created_by_user_role,
        include_private=include_private,
        search_type=search_type,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    start_index: int | Unset = 0,
    count: int | Unset = 5,
    created_by: str | Unset = UNSET,
    created_by_user_role: str | Unset = UNSET,
    include_private: bool | Unset = UNSET,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | CardHolderNoteListResponse]:
    """Lists cardholder notes

    Args:
        token (str):
        start_index (int | Unset):  Default: 0.
        count (int | Unset):  Default: 5.
        created_by (str | Unset):
        created_by_user_role (str | Unset):
        include_private (bool | Unset):
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardHolderNoteListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        start_index=start_index,
        count=count,
        created_by=created_by,
        created_by_user_role=created_by_user_role,
        include_private=include_private,
        search_type=search_type,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    start_index: int | Unset = 0,
    count: int | Unset = 5,
    created_by: str | Unset = UNSET,
    created_by_user_role: str | Unset = UNSET,
    include_private: bool | Unset = UNSET,
    search_type: str | Unset = UNSET,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | CardHolderNoteListResponse | None:
    """Lists cardholder notes

    Args:
        token (str):
        start_index (int | Unset):  Default: 0.
        count (int | Unset):  Default: 5.
        created_by (str | Unset):
        created_by_user_role (str | Unset):
        include_private (bool | Unset):
        search_type (str | Unset):
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardHolderNoteListResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            start_index=start_index,
            count=count,
            created_by=created_by,
            created_by_user_role=created_by_user_role,
            include_private=include_private,
            search_type=search_type,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
