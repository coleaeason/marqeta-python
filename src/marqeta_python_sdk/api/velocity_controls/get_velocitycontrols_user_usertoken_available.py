from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.velocity_control_balance_list_response import VelocityControlBalanceListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    user_token: str,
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
        "url": "/velocitycontrols/user/{user_token}/available".format(
            user_token=quote(str(user_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | VelocityControlBalanceListResponse | None:
    if response.status_code == 200:
        response_200 = VelocityControlBalanceListResponse.from_dict(response.json())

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
) -> Response[Any | VelocityControlBalanceListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | VelocityControlBalanceListResponse]:
    """List user velocity control balances

     Retrieves a list of the available balances of the velocity controls associated with a user.
    This operation is unavailable for velocity controls with a window of `TRANSACTION`, because
    available balances do not apply to single-transaction velocity windows.

    Depending on the control, the balance can include an available monetary amount, the number of
    transactions remaining, and the number of days remaining in the time window.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        user_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VelocityControlBalanceListResponse]
    """

    kwargs = _get_kwargs(
        user_token=user_token,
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
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | VelocityControlBalanceListResponse | None:
    """List user velocity control balances

     Retrieves a list of the available balances of the velocity controls associated with a user.
    This operation is unavailable for velocity controls with a window of `TRANSACTION`, because
    available balances do not apply to single-transaction velocity windows.

    Depending on the control, the balance can include an available monetary amount, the number of
    transactions remaining, and the number of days remaining in the time window.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        user_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VelocityControlBalanceListResponse
    """

    return sync_detailed(
        user_token=user_token,
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | VelocityControlBalanceListResponse]:
    """List user velocity control balances

     Retrieves a list of the available balances of the velocity controls associated with a user.
    This operation is unavailable for velocity controls with a window of `TRANSACTION`, because
    available balances do not apply to single-transaction velocity windows.

    Depending on the control, the balance can include an available monetary amount, the number of
    transactions remaining, and the number of days remaining in the time window.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        user_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VelocityControlBalanceListResponse]
    """

    kwargs = _get_kwargs(
        user_token=user_token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | VelocityControlBalanceListResponse | None:
    """List user velocity control balances

     Retrieves a list of the available balances of the velocity controls associated with a user.
    This operation is unavailable for velocity controls with a window of `TRANSACTION`, because
    available balances do not apply to single-transaction velocity windows.

    Depending on the control, the balance can include an available monetary amount, the number of
    transactions remaining, and the number of days remaining in the time window.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        user_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VelocityControlBalanceListResponse
    """

    return (
        await asyncio_detailed(
            user_token=user_token,
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
