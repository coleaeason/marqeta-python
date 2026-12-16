from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_transactions_fundingsource_fundingsourcetoken_polarity import (
    GetTransactionsFundingsourceFundingsourcetokenPolarity,
)
from ...models.get_transactions_fundingsource_fundingsourcetoken_sort_by import (
    GetTransactionsFundingsourceFundingsourcetokenSortBy,
)
from ...models.transaction_model_list_response import TransactionModelListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    funding_source_token: str,
    *,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: GetTransactionsFundingsourceFundingsourcetokenSortBy
    | Unset = GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    polarity: GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset = UNSET,
    version: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["type"] = type_

    json_polarity: str | Unset = UNSET
    if not isinstance(polarity, Unset):
        json_polarity = polarity.value

    params["polarity"] = json_polarity

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transactions/fundingsource/{funding_source_token}".format(
            funding_source_token=quote(str(funding_source_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TransactionModelListResponse | None:
    if response.status_code == 200:
        response_200 = TransactionModelListResponse.from_dict(response.json())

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
) -> Response[Any | TransactionModelListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: GetTransactionsFundingsourceFundingsourcetokenSortBy
    | Unset = GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    polarity: GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Response[Any | TransactionModelListResponse]:
    """List transactions for a funding account

     List transactions for a specific funding source.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query
    parameters in your request.

    By default, `GET /transactions/fundingsource/{funding_source_token}` returns transactions having
    either `PENDING` or `COMPLETION` states.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        funding_source_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (GetTransactionsFundingsourceFundingsourcetokenSortBy | Unset):  Default:
            GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2.
        start_date (str | Unset):
        end_date (str | Unset):
        type_ (str | Unset):
        polarity (GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TransactionModelListResponse]
    """

    kwargs = _get_kwargs(
        funding_source_token=funding_source_token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        start_date=start_date,
        end_date=end_date,
        type_=type_,
        polarity=polarity,
        version=version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: GetTransactionsFundingsourceFundingsourcetokenSortBy
    | Unset = GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    polarity: GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Any | TransactionModelListResponse | None:
    """List transactions for a funding account

     List transactions for a specific funding source.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query
    parameters in your request.

    By default, `GET /transactions/fundingsource/{funding_source_token}` returns transactions having
    either `PENDING` or `COMPLETION` states.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        funding_source_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (GetTransactionsFundingsourceFundingsourcetokenSortBy | Unset):  Default:
            GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2.
        start_date (str | Unset):
        end_date (str | Unset):
        type_ (str | Unset):
        polarity (GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TransactionModelListResponse
    """

    return sync_detailed(
        funding_source_token=funding_source_token,
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        start_date=start_date,
        end_date=end_date,
        type_=type_,
        polarity=polarity,
        version=version,
    ).parsed


async def asyncio_detailed(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: GetTransactionsFundingsourceFundingsourcetokenSortBy
    | Unset = GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    polarity: GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Response[Any | TransactionModelListResponse]:
    """List transactions for a funding account

     List transactions for a specific funding source.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query
    parameters in your request.

    By default, `GET /transactions/fundingsource/{funding_source_token}` returns transactions having
    either `PENDING` or `COMPLETION` states.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        funding_source_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (GetTransactionsFundingsourceFundingsourcetokenSortBy | Unset):  Default:
            GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2.
        start_date (str | Unset):
        end_date (str | Unset):
        type_ (str | Unset):
        polarity (GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TransactionModelListResponse]
    """

    kwargs = _get_kwargs(
        funding_source_token=funding_source_token,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        start_date=start_date,
        end_date=end_date,
        type_=type_,
        polarity=polarity,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: GetTransactionsFundingsourceFundingsourcetokenSortBy
    | Unset = GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    polarity: GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset = UNSET,
    version: str | Unset = UNSET,
) -> Any | TransactionModelListResponse | None:
    """List transactions for a funding account

     List transactions for a specific funding source.

    By default, this endpoint returns transactions conducted within the last 30 days.
    To return transactions older than 30 days, you must include the `start_date` and `end_date` query
    parameters in your request.

    By default, `GET /transactions/fundingsource/{funding_source_token}` returns transactions having
    either `PENDING` or `COMPLETION` states.

    This endpoint supports <</core-api/field-filtering, field filtering>> and <</core-api/sorting-and-
    pagination, pagination>>.

    Args:
        funding_source_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (GetTransactionsFundingsourceFundingsourcetokenSortBy | Unset):  Default:
            GetTransactionsFundingsourceFundingsourcetokenSortBy.VALUE_2.
        start_date (str | Unset):
        end_date (str | Unset):
        type_ (str | Unset):
        polarity (GetTransactionsFundingsourceFundingsourcetokenPolarity | Unset):
        version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TransactionModelListResponse
    """

    return (
        await asyncio_detailed(
            funding_source_token=funding_source_token,
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
            start_date=start_date,
            end_date=end_date,
            type_=type_,
            polarity=polarity,
            version=version,
        )
    ).parsed
