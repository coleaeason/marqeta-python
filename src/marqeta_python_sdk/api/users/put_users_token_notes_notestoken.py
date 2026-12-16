from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cardholder_note_response_model import CardholderNoteResponseModel
from ...models.cardholder_note_update_request_model import CardholderNoteUpdateRequestModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    notes_token: str,
    *,
    body: CardholderNoteUpdateRequestModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/users/{token}/notes/{notes_token}".format(
            token=quote(str(token), safe=""),
            notes_token=quote(str(notes_token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CardholderNoteResponseModel | None:
    if response.status_code == 201:
        response_201 = CardholderNoteResponseModel.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CardholderNoteResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    notes_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardholderNoteUpdateRequestModel | Unset = UNSET,
) -> Response[Any | CardholderNoteResponseModel]:
    """Updates a specific note for a cardholder

    Args:
        token (str):
        notes_token (str):
        body (CardholderNoteUpdateRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardholderNoteResponseModel]
    """

    kwargs = _get_kwargs(
        token=token,
        notes_token=notes_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    notes_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardholderNoteUpdateRequestModel | Unset = UNSET,
) -> Any | CardholderNoteResponseModel | None:
    """Updates a specific note for a cardholder

    Args:
        token (str):
        notes_token (str):
        body (CardholderNoteUpdateRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardholderNoteResponseModel
    """

    return sync_detailed(
        token=token,
        notes_token=notes_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    notes_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardholderNoteUpdateRequestModel | Unset = UNSET,
) -> Response[Any | CardholderNoteResponseModel]:
    """Updates a specific note for a cardholder

    Args:
        token (str):
        notes_token (str):
        body (CardholderNoteUpdateRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardholderNoteResponseModel]
    """

    kwargs = _get_kwargs(
        token=token,
        notes_token=notes_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    notes_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardholderNoteUpdateRequestModel | Unset = UNSET,
) -> Any | CardholderNoteResponseModel | None:
    """Updates a specific note for a cardholder

    Args:
        token (str):
        notes_token (str):
        body (CardholderNoteUpdateRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardholderNoteResponseModel
    """

    return (
        await asyncio_detailed(
            token=token,
            notes_token=notes_token,
            client=client,
            body=body,
        )
    ).parsed
