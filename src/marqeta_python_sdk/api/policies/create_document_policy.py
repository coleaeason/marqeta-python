from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.policy_document_create_req import PolicyDocumentCreateReq
from ...models.policy_document_response import PolicyDocumentResponse
from ...types import Response


def _get_kwargs(
    *,
    body: PolicyDocumentCreateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/policies/documents",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PolicyDocumentResponse:
    if response.status_code == 201:
        response_201 = PolicyDocumentResponse.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentCreateReq,
) -> Response[Error | PolicyDocumentResponse]:
    """Create document policy

     Create a new document policy, which consists of all the pre- and post-application disclosures and
    credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        body (PolicyDocumentCreateReq): Contains information on a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyDocumentResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentCreateReq,
) -> Error | PolicyDocumentResponse | None:
    """Create document policy

     Create a new document policy, which consists of all the pre- and post-application disclosures and
    credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        body (PolicyDocumentCreateReq): Contains information on a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyDocumentResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentCreateReq,
) -> Response[Error | PolicyDocumentResponse]:
    """Create document policy

     Create a new document policy, which consists of all the pre- and post-application disclosures and
    credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        body (PolicyDocumentCreateReq): Contains information on a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyDocumentResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PolicyDocumentCreateReq,
) -> Error | PolicyDocumentResponse | None:
    """Create document policy

     Create a new document policy, which consists of all the pre- and post-application disclosures and
    credit program documents known as assets and templates.
    Assets contain finalized values after a bundle is created; templates do not contain finalized
    values.

    Args:
        body (PolicyDocumentCreateReq): Contains information on a document policy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyDocumentResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
