from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bad_request_error import BadRequestError
from ...models.forbidden_error import ForbiddenError
from ...models.fraud_feedback_request import FraudFeedbackRequest
from ...models.fraud_feedback_response import FraudFeedbackResponse
from ...models.internal_server_error import InternalServerError
from ...models.unauthorized_error import UnauthorizedError
from ...types import Response


def _get_kwargs(
    *,
    body: FraudFeedbackRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/feedback/fraud",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError | None:
    if response.status_code == 201:
        response_201 = FraudFeedbackResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = BadRequestError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = UnauthorizedError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ForbiddenError.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = InternalServerError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: FraudFeedbackRequest,
) -> Response[BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError]:
    """Creates a fraud feedback

     This endpoint is to get a fraud feedback from the customer.

    Args:
        body (FraudFeedbackRequest): of the fraud object

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError]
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
    body: FraudFeedbackRequest,
) -> BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError | None:
    """Creates a fraud feedback

     This endpoint is to get a fraud feedback from the customer.

    Args:
        body (FraudFeedbackRequest): of the fraud object

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: FraudFeedbackRequest,
) -> Response[BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError]:
    """Creates a fraud feedback

     This endpoint is to get a fraud feedback from the customer.

    Args:
        body (FraudFeedbackRequest): of the fraud object

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: FraudFeedbackRequest,
) -> BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError | None:
    """Creates a fraud feedback

     This endpoint is to get a fraud feedback from the customer.

    Args:
        body (FraudFeedbackRequest): of the fraud object

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BadRequestError | ForbiddenError | FraudFeedbackResponse | InternalServerError | UnauthorizedError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
