from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_report_file_response import AdsReportFileResponse
from ...types import Response


def _get_kwargs(
    report_id: str,
    file_id: str,
    *,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/aliasdirectory/visa/reports/{report_id}/file/{file_id}".format(
            report_id=quote(str(report_id), safe=""),
            file_id=quote(str(file_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AdsReportFileResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AdsReportFileResponse.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[AdsReportFileResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    report_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any | list[AdsReportFileResponse]]:
    """Retrieve file by file ID and report ID

     Use this endpoint to retrieve a file by its file ID and report ID.

    Args:
        report_id (str):
        file_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AdsReportFileResponse]]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        file_id=file_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    report_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Any | list[AdsReportFileResponse] | None:
    """Retrieve file by file ID and report ID

     Use this endpoint to retrieve a file by its file ID and report ID.

    Args:
        report_id (str):
        file_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AdsReportFileResponse]
    """

    return sync_detailed(
        report_id=report_id,
        file_id=file_id,
        client=client,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    report_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any | list[AdsReportFileResponse]]:
    """Retrieve file by file ID and report ID

     Use this endpoint to retrieve a file by its file ID and report ID.

    Args:
        report_id (str):
        file_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AdsReportFileResponse]]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        file_id=file_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    report_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Any | list[AdsReportFileResponse] | None:
    """Retrieve file by file ID and report ID

     Use this endpoint to retrieve a file by its file ID and report ID.

    Args:
        report_id (str):
        file_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AdsReportFileResponse]
    """

    return (
        await asyncio_detailed(
            report_id=report_id,
            file_id=file_id,
            client=client,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
