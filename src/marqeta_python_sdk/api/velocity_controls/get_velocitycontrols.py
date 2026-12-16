from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.velocity_control_list_response import VelocityControlListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    card_product: str | Unset = UNSET,
    user: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["card_product"] = card_product

    params["user"] = user

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/velocitycontrols",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | VelocityControlListResponse | None:
    if response.status_code == 200:
        response_200 = VelocityControlListResponse.from_dict(response.json())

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
) -> Response[Any | VelocityControlListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    card_product: str | Unset = UNSET,
    user: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | VelocityControlListResponse]:
    """List velocity controls

     Retrieves a list of all the velocity controls associated with a specific user or card product, or
    lists all the velocity controls defined for your program.

    Include either a `user` or a `card_product` query parameter to indicate the user or card product
    whose associated velocity controls you want to retrieve (do not include both).

    To list all velocity controls for your program, omit the `user` and `card_product` query parameters
    from your request.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        card_product (str | Unset):
        user (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VelocityControlListResponse]
    """

    kwargs = _get_kwargs(
        card_product=card_product,
        user=user,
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
    *,
    client: AuthenticatedClient | Client,
    card_product: str | Unset = UNSET,
    user: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | VelocityControlListResponse | None:
    """List velocity controls

     Retrieves a list of all the velocity controls associated with a specific user or card product, or
    lists all the velocity controls defined for your program.

    Include either a `user` or a `card_product` query parameter to indicate the user or card product
    whose associated velocity controls you want to retrieve (do not include both).

    To list all velocity controls for your program, omit the `user` and `card_product` query parameters
    from your request.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        card_product (str | Unset):
        user (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VelocityControlListResponse
    """

    return sync_detailed(
        client=client,
        card_product=card_product,
        user=user,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    card_product: str | Unset = UNSET,
    user: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | VelocityControlListResponse]:
    """List velocity controls

     Retrieves a list of all the velocity controls associated with a specific user or card product, or
    lists all the velocity controls defined for your program.

    Include either a `user` or a `card_product` query parameter to indicate the user or card product
    whose associated velocity controls you want to retrieve (do not include both).

    To list all velocity controls for your program, omit the `user` and `card_product` query parameters
    from your request.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        card_product (str | Unset):
        user (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VelocityControlListResponse]
    """

    kwargs = _get_kwargs(
        card_product=card_product,
        user=user,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    card_product: str | Unset = UNSET,
    user: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | VelocityControlListResponse | None:
    """List velocity controls

     Retrieves a list of all the velocity controls associated with a specific user or card product, or
    lists all the velocity controls defined for your program.

    Include either a `user` or a `card_product` query parameter to indicate the user or card product
    whose associated velocity controls you want to retrieve (do not include both).

    To list all velocity controls for your program, omit the `user` and `card_product` query parameters
    from your request.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        card_product (str | Unset):
        user (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VelocityControlListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            card_product=card_product,
            user=user,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
