from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.business_director_request_model import BusinessDirectorRequestModel
from ...models.business_director_response_model import BusinessDirectorResponseModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    business_token: str,
    token: str,
    *,
    body: BusinessDirectorRequestModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/businesses/{business_token}/directors/{token}".format(
            business_token=quote(str(business_token), safe=""),
            token=quote(str(token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | BusinessDirectorResponseModel | None:
    if response.status_code == 201:
        response_201 = BusinessDirectorResponseModel.from_dict(response.json())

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
) -> Response[Any | BusinessDirectorResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    business_token: str,
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: BusinessDirectorRequestModel | Unset = UNSET,
) -> Response[Any | BusinessDirectorResponseModel]:
    """Updates a specific business director for a business

    Args:
        business_token (str):
        token (str):
        body (BusinessDirectorRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BusinessDirectorResponseModel]
    """

    kwargs = _get_kwargs(
        business_token=business_token,
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    business_token: str,
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: BusinessDirectorRequestModel | Unset = UNSET,
) -> Any | BusinessDirectorResponseModel | None:
    """Updates a specific business director for a business

    Args:
        business_token (str):
        token (str):
        body (BusinessDirectorRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BusinessDirectorResponseModel
    """

    return sync_detailed(
        business_token=business_token,
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    business_token: str,
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: BusinessDirectorRequestModel | Unset = UNSET,
) -> Response[Any | BusinessDirectorResponseModel]:
    """Updates a specific business director for a business

    Args:
        business_token (str):
        token (str):
        body (BusinessDirectorRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BusinessDirectorResponseModel]
    """

    kwargs = _get_kwargs(
        business_token=business_token,
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    business_token: str,
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: BusinessDirectorRequestModel | Unset = UNSET,
) -> Any | BusinessDirectorResponseModel | None:
    """Updates a specific business director for a business

    Args:
        business_token (str):
        token (str):
        body (BusinessDirectorRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BusinessDirectorResponseModel
    """

    return (
        await asyncio_detailed(
            business_token=business_token,
            token=token,
            client=client,
            body=body,
        )
    ).parsed
