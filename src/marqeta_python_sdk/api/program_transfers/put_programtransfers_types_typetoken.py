from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.program_transfer_type_request import ProgramTransferTypeRequest
from ...models.program_transfer_type_response import ProgramTransferTypeResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    type_token: str,
    *,
    body: ProgramTransferTypeRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/programtransfers/types/{type_token}".format(
            type_token=quote(str(type_token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ProgramTransferTypeResponse | None:
    if response.status_code == 200:
        response_200 = ProgramTransferTypeResponse.from_dict(response.json())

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
) -> Response[Any | ProgramTransferTypeResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProgramTransferTypeRequest | Unset = UNSET,
) -> Response[Any | ProgramTransferTypeResponse]:
    r"""Update program transfer type

     Use this endpoint to update a program transfer type.
    Include the `type_token` path parameter to indicate the program transfer type to update.
    Add the modified detail parameters to the body of the request in link:http://www.json.org/[JSON,
    window=\"_blank\"] format.
    Only values of parameters in the request are modified; all others are left unchanged.

    Args:
        type_token (str):
        body (ProgramTransferTypeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProgramTransferTypeResponse]
    """

    kwargs = _get_kwargs(
        type_token=type_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    type_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProgramTransferTypeRequest | Unset = UNSET,
) -> Any | ProgramTransferTypeResponse | None:
    r"""Update program transfer type

     Use this endpoint to update a program transfer type.
    Include the `type_token` path parameter to indicate the program transfer type to update.
    Add the modified detail parameters to the body of the request in link:http://www.json.org/[JSON,
    window=\"_blank\"] format.
    Only values of parameters in the request are modified; all others are left unchanged.

    Args:
        type_token (str):
        body (ProgramTransferTypeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProgramTransferTypeResponse
    """

    return sync_detailed(
        type_token=type_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    type_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProgramTransferTypeRequest | Unset = UNSET,
) -> Response[Any | ProgramTransferTypeResponse]:
    r"""Update program transfer type

     Use this endpoint to update a program transfer type.
    Include the `type_token` path parameter to indicate the program transfer type to update.
    Add the modified detail parameters to the body of the request in link:http://www.json.org/[JSON,
    window=\"_blank\"] format.
    Only values of parameters in the request are modified; all others are left unchanged.

    Args:
        type_token (str):
        body (ProgramTransferTypeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProgramTransferTypeResponse]
    """

    kwargs = _get_kwargs(
        type_token=type_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProgramTransferTypeRequest | Unset = UNSET,
) -> Any | ProgramTransferTypeResponse | None:
    r"""Update program transfer type

     Use this endpoint to update a program transfer type.
    Include the `type_token` path parameter to indicate the program transfer type to update.
    Add the modified detail parameters to the body of the request in link:http://www.json.org/[JSON,
    window=\"_blank\"] format.
    Only values of parameters in the request are modified; all others are left unchanged.

    Args:
        type_token (str):
        body (ProgramTransferTypeRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProgramTransferTypeResponse
    """

    return (
        await asyncio_detailed(
            type_token=type_token,
            client=client,
            body=body,
        )
    ).parsed
