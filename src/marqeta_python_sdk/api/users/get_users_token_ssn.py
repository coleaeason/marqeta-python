from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ssn_response_model import SsnResponseModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    full_ssn: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["full_ssn"] = full_ssn

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/{token}/ssn".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | SsnResponseModel | None:
    if response.status_code == 200:
        response_200 = SsnResponseModel.from_dict(response.json())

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
) -> Response[Any | SsnResponseModel]:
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
    full_ssn: bool | Unset = UNSET,
) -> Response[Any | SsnResponseModel]:
    """Retrieve user identification number

     To retrieve the government-issued identification number for a user, send a `GET` request to the
    `/users/{token}/ssn` endpoint.
    Include the `token` path parameter to specify the user whose identification number (SSN, ITIN, TIN,
    NIN, SIN) you wish to return.
    You can indicate whether to return the full number or the last four digits only.

    Args:
        token (str):
        full_ssn (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SsnResponseModel]
    """

    kwargs = _get_kwargs(
        token=token,
        full_ssn=full_ssn,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    full_ssn: bool | Unset = UNSET,
) -> Any | SsnResponseModel | None:
    """Retrieve user identification number

     To retrieve the government-issued identification number for a user, send a `GET` request to the
    `/users/{token}/ssn` endpoint.
    Include the `token` path parameter to specify the user whose identification number (SSN, ITIN, TIN,
    NIN, SIN) you wish to return.
    You can indicate whether to return the full number or the last four digits only.

    Args:
        token (str):
        full_ssn (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SsnResponseModel
    """

    return sync_detailed(
        token=token,
        client=client,
        full_ssn=full_ssn,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    full_ssn: bool | Unset = UNSET,
) -> Response[Any | SsnResponseModel]:
    """Retrieve user identification number

     To retrieve the government-issued identification number for a user, send a `GET` request to the
    `/users/{token}/ssn` endpoint.
    Include the `token` path parameter to specify the user whose identification number (SSN, ITIN, TIN,
    NIN, SIN) you wish to return.
    You can indicate whether to return the full number or the last four digits only.

    Args:
        token (str):
        full_ssn (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SsnResponseModel]
    """

    kwargs = _get_kwargs(
        token=token,
        full_ssn=full_ssn,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    full_ssn: bool | Unset = UNSET,
) -> Any | SsnResponseModel | None:
    """Retrieve user identification number

     To retrieve the government-issued identification number for a user, send a `GET` request to the
    `/users/{token}/ssn` endpoint.
    Include the `token` path parameter to specify the user whose identification number (SSN, ITIN, TIN,
    NIN, SIN) you wish to return.
    You can indicate whether to return the full number or the last four digits only.

    Args:
        token (str):
        full_ssn (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SsnResponseModel
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            full_ssn=full_ssn,
        )
    ).parsed
