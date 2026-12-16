from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_tokenization_authentication_decision_request import PostTokenizationAuthenticationDecisionRequest
from ...models.post_tokenization_authentication_decision_response import PostTokenizationAuthenticationDecisionResponse
from ...types import Response


def _get_kwargs(
    *,
    body: PostTokenizationAuthenticationDecisionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/postTokenizationAuthenticationDecision",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PostTokenizationAuthenticationDecisionResponse | None:
    if response.status_code == 200:
        response_200 = PostTokenizationAuthenticationDecisionResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PostTokenizationAuthenticationDecisionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PostTokenizationAuthenticationDecisionRequest,
) -> Response[PostTokenizationAuthenticationDecisionResponse]:
    """Submit a post-tokenization authentication decision

     Use this endpoint to submit a post-tokenization authentication decision from the customer to Marqeta
    in a secure card on file scenario.
    Marqeta validates the request, stores it, and forwards the authentication decision to Mastercard
    MDES in real time.
    Marqeta then returns the MDES response back to the customer synchronously.
    This enables issuers to notify Mastercard Digital Enablement Service (MDES) of the cardholder's
    authentication outcome following tokenization, ensuring that the token requestor receives timely and
    accurate decisioning.

    Args:
        body (PostTokenizationAuthenticationDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostTokenizationAuthenticationDecisionResponse]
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
    client: AuthenticatedClient | Client,
    body: PostTokenizationAuthenticationDecisionRequest,
) -> PostTokenizationAuthenticationDecisionResponse | None:
    """Submit a post-tokenization authentication decision

     Use this endpoint to submit a post-tokenization authentication decision from the customer to Marqeta
    in a secure card on file scenario.
    Marqeta validates the request, stores it, and forwards the authentication decision to Mastercard
    MDES in real time.
    Marqeta then returns the MDES response back to the customer synchronously.
    This enables issuers to notify Mastercard Digital Enablement Service (MDES) of the cardholder's
    authentication outcome following tokenization, ensuring that the token requestor receives timely and
    accurate decisioning.

    Args:
        body (PostTokenizationAuthenticationDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostTokenizationAuthenticationDecisionResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PostTokenizationAuthenticationDecisionRequest,
) -> Response[PostTokenizationAuthenticationDecisionResponse]:
    """Submit a post-tokenization authentication decision

     Use this endpoint to submit a post-tokenization authentication decision from the customer to Marqeta
    in a secure card on file scenario.
    Marqeta validates the request, stores it, and forwards the authentication decision to Mastercard
    MDES in real time.
    Marqeta then returns the MDES response back to the customer synchronously.
    This enables issuers to notify Mastercard Digital Enablement Service (MDES) of the cardholder's
    authentication outcome following tokenization, ensuring that the token requestor receives timely and
    accurate decisioning.

    Args:
        body (PostTokenizationAuthenticationDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostTokenizationAuthenticationDecisionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PostTokenizationAuthenticationDecisionRequest,
) -> PostTokenizationAuthenticationDecisionResponse | None:
    """Submit a post-tokenization authentication decision

     Use this endpoint to submit a post-tokenization authentication decision from the customer to Marqeta
    in a secure card on file scenario.
    Marqeta validates the request, stores it, and forwards the authentication decision to Mastercard
    MDES in real time.
    Marqeta then returns the MDES response back to the customer synchronously.
    This enables issuers to notify Mastercard Digital Enablement Service (MDES) of the cardholder's
    authentication outcome following tokenization, ensuring that the token requestor receives timely and
    accurate decisioning.

    Args:
        body (PostTokenizationAuthenticationDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostTokenizationAuthenticationDecisionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
