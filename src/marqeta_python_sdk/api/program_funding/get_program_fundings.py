from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.program_funding_page import ProgramFundingPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    short_code: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["short_code"] = short_code

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/admin/programs/funding",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ProgramFundingPage:
    if response.status_code == 200:
        response_200 = ProgramFundingPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProgramFundingPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    short_code: str | Unset = UNSET,
) -> Response[Error | ProgramFundingPage]:
    """List program fundings

     Retrieve an array of program funding entries.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2014-01-01.
        end_date (str | Unset):  Example: 2014-04-01.
        short_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProgramFundingPage]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        short_code=short_code,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    short_code: str | Unset = UNSET,
) -> Error | ProgramFundingPage | None:
    """List program fundings

     Retrieve an array of program funding entries.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2014-01-01.
        end_date (str | Unset):  Example: 2014-04-01.
        short_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProgramFundingPage
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        short_code=short_code,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    short_code: str | Unset = UNSET,
) -> Response[Error | ProgramFundingPage]:
    """List program fundings

     Retrieve an array of program funding entries.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2014-01-01.
        end_date (str | Unset):  Example: 2014-04-01.
        short_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProgramFundingPage]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        short_code=short_code,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    short_code: str | Unset = UNSET,
) -> Error | ProgramFundingPage | None:
    """List program fundings

     Retrieve an array of program funding entries.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2014-01-01.
        end_date (str | Unset):  Example: 2014-04-01.
        short_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProgramFundingPage
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            start_date=start_date,
            end_date=end_date,
            short_code=short_code,
        )
    ).parsed
