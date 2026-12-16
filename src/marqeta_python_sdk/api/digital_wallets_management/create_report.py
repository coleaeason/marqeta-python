from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_create_report_request import AdsCreateReportRequest
from ...models.create_report_response_200 import CreateReportResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: AdsCreateReportRequest,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/aliasdirectory/visa/reports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CreateReportResponse200 | None:
    if response.status_code == 200:
        response_200 = CreateReportResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CreateReportResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateReportRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any | CreateReportResponse200]:
    """Create a report request

     Use this endpoint to create a new report request.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateReportRequest): ADS create report request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateReportResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateReportRequest,
    req_sys_id: str,
    participant_id: str,
) -> Any | CreateReportResponse200 | None:
    """Create a report request

     Use this endpoint to create a new report request.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateReportRequest): ADS create report request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateReportResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateReportRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any | CreateReportResponse200]:
    """Create a report request

     Use this endpoint to create a new report request.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateReportRequest): ADS create report request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateReportResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateReportRequest,
    req_sys_id: str,
    participant_id: str,
) -> Any | CreateReportResponse200 | None:
    """Create a report request

     Use this endpoint to create a new report request.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateReportRequest): ADS create report request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateReportResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
