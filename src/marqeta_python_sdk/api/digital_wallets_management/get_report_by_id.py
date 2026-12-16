from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_get_report_status_response import AdsGetReportStatusResponse
from ...types import Response


def _get_kwargs(
    report_id: str,
    *,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/aliasdirectory/visa/reports/{report_id}".format(
            report_id=quote(str(report_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdsGetReportStatusResponse | Any | None:
    if response.status_code == 200:
        response_200 = AdsGetReportStatusResponse.from_dict(response.json())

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
) -> Response[AdsGetReportStatusResponse | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    report_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsGetReportStatusResponse | Any]:
    """Retrieve report status by report ID

     Use this endpoint to retrieve the status of a report by its report ID.

    Args:
        report_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsGetReportStatusResponse | Any]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    report_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> AdsGetReportStatusResponse | Any | None:
    """Retrieve report status by report ID

     Use this endpoint to retrieve the status of a report by its report ID.

    Args:
        report_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsGetReportStatusResponse | Any
    """

    return sync_detailed(
        report_id=report_id,
        client=client,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    report_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsGetReportStatusResponse | Any]:
    """Retrieve report status by report ID

     Use this endpoint to retrieve the status of a report by its report ID.

    Args:
        report_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsGetReportStatusResponse | Any]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    report_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> AdsGetReportStatusResponse | Any | None:
    """Retrieve report status by report ID

     Use this endpoint to retrieve the status of a report by its report ID.

    Args:
        report_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsGetReportStatusResponse | Any
    """

    return (
        await asyncio_detailed(
            report_id=report_id,
            client=client,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
