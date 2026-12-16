from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chargeback_list_response import ChargebackListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    network_reference_id: str | Unset = UNSET,
    transaction_token: str | Unset = UNSET,
    amount: str | Unset = UNSET,
    states: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    network_case_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["network_reference_id"] = network_reference_id

    params["transaction_token"] = transaction_token

    params["amount"] = amount

    params["states"] = states

    params["sort_by"] = sort_by

    params["network_case_id"] = network_case_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/chargebacks",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ChargebackListResponse | None:
    if response.status_code == 200:
        response_200 = ChargebackListResponse.from_dict(response.json())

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
) -> Response[Any | ChargebackListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    network_reference_id: str | Unset = UNSET,
    transaction_token: str | Unset = UNSET,
    amount: str | Unset = UNSET,
    states: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    network_case_id: str | Unset = UNSET,
) -> Response[Any | ChargebackListResponse]:
    """List all chargebacks

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        network_reference_id (str | Unset):
        transaction_token (str | Unset):
        amount (str | Unset):
        states (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        network_case_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ChargebackListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        network_reference_id=network_reference_id,
        transaction_token=transaction_token,
        amount=amount,
        states=states,
        sort_by=sort_by,
        network_case_id=network_case_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    network_reference_id: str | Unset = UNSET,
    transaction_token: str | Unset = UNSET,
    amount: str | Unset = UNSET,
    states: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    network_case_id: str | Unset = UNSET,
) -> Any | ChargebackListResponse | None:
    """List all chargebacks

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        network_reference_id (str | Unset):
        transaction_token (str | Unset):
        amount (str | Unset):
        states (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        network_case_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ChargebackListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        network_reference_id=network_reference_id,
        transaction_token=transaction_token,
        amount=amount,
        states=states,
        sort_by=sort_by,
        network_case_id=network_case_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    network_reference_id: str | Unset = UNSET,
    transaction_token: str | Unset = UNSET,
    amount: str | Unset = UNSET,
    states: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    network_case_id: str | Unset = UNSET,
) -> Response[Any | ChargebackListResponse]:
    """List all chargebacks

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        network_reference_id (str | Unset):
        transaction_token (str | Unset):
        amount (str | Unset):
        states (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        network_case_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ChargebackListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        network_reference_id=network_reference_id,
        transaction_token=transaction_token,
        amount=amount,
        states=states,
        sort_by=sort_by,
        network_case_id=network_case_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    network_reference_id: str | Unset = UNSET,
    transaction_token: str | Unset = UNSET,
    amount: str | Unset = UNSET,
    states: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    network_case_id: str | Unset = UNSET,
) -> Any | ChargebackListResponse | None:
    """List all chargebacks

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        network_reference_id (str | Unset):
        transaction_token (str | Unset):
        amount (str | Unset):
        states (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        network_case_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ChargebackListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            network_reference_id=network_reference_id,
            transaction_token=transaction_token,
            amount=amount,
            states=states,
            sort_by=sort_by,
            network_case_id=network_case_id,
        )
    ).parsed
