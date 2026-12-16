from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.policy_document_response import PolicyDocumentResponse
from ...models.policy_document_update_req import PolicyDocumentUpdateReq
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: PolicyDocumentUpdateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/policies/documents/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PolicyDocumentResponse:
    if response.status_code == 200:
        response_200 = PolicyDocumentResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PolicyDocumentResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentUpdateReq,
) -> Response[Error | PolicyDocumentResponse]:
    """Update document policy

     Update a specific document policy, which consists of all the pre- and post-application disclosures
    and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        token (str):
        body (PolicyDocumentUpdateReq): Request details to update a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyDocumentResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentUpdateReq,
) -> Error | PolicyDocumentResponse | None:
    """Update document policy

     Update a specific document policy, which consists of all the pre- and post-application disclosures
    and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        token (str):
        body (PolicyDocumentUpdateReq): Request details to update a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyDocumentResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentUpdateReq,
) -> Response[Error | PolicyDocumentResponse]:
    """Update document policy

     Update a specific document policy, which consists of all the pre- and post-application disclosures
    and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        token (str):
        body (PolicyDocumentUpdateReq): Request details to update a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyDocumentResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentUpdateReq,
) -> Error | PolicyDocumentResponse | None:
    """Update document policy

     Update a specific document policy, which consists of all the pre- and post-application disclosures
    and credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        token (str):
        body (PolicyDocumentUpdateReq): Request details to update a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyDocumentResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
