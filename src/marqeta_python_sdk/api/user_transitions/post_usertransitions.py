from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_transition_request import UserTransitionRequest
from ...models.user_transition_response import UserTransitionResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: UserTransitionRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/usertransitions",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UserTransitionResponse | None:
    if response.status_code == 201:
        response_201 = UserTransitionResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 412:
        response_412 = cast(Any, None)
        return response_412

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | UserTransitionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UserTransitionRequest | Unset = UNSET,
) -> Response[Any | UserTransitionResponse]:
    r"""Create user transition

     This endpoint enables you to change a user's status, depending on your role and the previous status
    change.
    By changing a user's status, you can control the user's capabilities and the setting of the
    `user.active` field.
    Do not set the value of the `user.active` field directly.

    [cols=\"2a,4a,3a\"]
    |===
    | The user.status Field | Description | User Limitations

    | `UNVERIFIED`
    | Initial status of a new user belonging to an account holder group where KYC is always required.

    *Allowable Transitions:*  +
    `ACTIVE`, `CLOSED`, `TERMINATED`
    | Cannot activate cards or load funds.

    *user.active Field:*  +
    `false`

    | `LIMITED`
    | Initial status of a new user belonging to an account holder group where KYC is conditionally
    required.

    *Allowable Transitions:*  +
    `ACTIVE`, `SUSPENDED`, `CLOSED`
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    *user.active Field:*  +
    `true`

    | `ACTIVE`
    | Status of a user who has passed KYC, or initial status of a new user belonging to an account
    holder group where KYC is never required.

    *Allowable Transitions:*  +
    `SUSPENDED`, `CLOSED`, `UNVERIFIED`
    | None.

    *user.active Field:*  +
    `true`

    | `SUSPENDED`
    | The user is temporarily inactive.

    Transitioning a suspended user to the `ACTIVE` status is restricted, based on your role and the
    details of the previous status change.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `CLOSED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `CLOSED`
    | The user is permanently inactive.

    In general, the `CLOSED` status should be terminal.
    For exceptional cases, you can transition a user to other statuses, depending on your role and the
    details of the previous status change.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `SUSPENDED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `TERMINATED`
    | The user account is permanently closed.
    Use the `TERMINATED` state to comply with regulatory requirements, such as the requirement that a
    user account be irreversibly closed when it does not pass Know Your Customer (KYC) verification.

    *NOTE:* `TERMINATED` is a terminal status.
    You must have the Admin or Program Manager role to transition a user to the `TERMINATED` state.
    You cannot transition a user from `TERMINATED` to any other state.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*   +
    None
    | Cannot load funds, activate cards, or transact.

    *The user.active field:*   +
    `false`

    |===

    [NOTE]
    The Marqeta platform transitions a user's status in response to certain events.
    For example, a user in the `UNVERIFIED` status is transitioned to `ACTIVE` when the user passes KYC
    verification.

    Args:
        body (UserTransitionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserTransitionResponse]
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
    body: UserTransitionRequest | Unset = UNSET,
) -> Any | UserTransitionResponse | None:
    r"""Create user transition

     This endpoint enables you to change a user's status, depending on your role and the previous status
    change.
    By changing a user's status, you can control the user's capabilities and the setting of the
    `user.active` field.
    Do not set the value of the `user.active` field directly.

    [cols=\"2a,4a,3a\"]
    |===
    | The user.status Field | Description | User Limitations

    | `UNVERIFIED`
    | Initial status of a new user belonging to an account holder group where KYC is always required.

    *Allowable Transitions:*  +
    `ACTIVE`, `CLOSED`, `TERMINATED`
    | Cannot activate cards or load funds.

    *user.active Field:*  +
    `false`

    | `LIMITED`
    | Initial status of a new user belonging to an account holder group where KYC is conditionally
    required.

    *Allowable Transitions:*  +
    `ACTIVE`, `SUSPENDED`, `CLOSED`
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    *user.active Field:*  +
    `true`

    | `ACTIVE`
    | Status of a user who has passed KYC, or initial status of a new user belonging to an account
    holder group where KYC is never required.

    *Allowable Transitions:*  +
    `SUSPENDED`, `CLOSED`, `UNVERIFIED`
    | None.

    *user.active Field:*  +
    `true`

    | `SUSPENDED`
    | The user is temporarily inactive.

    Transitioning a suspended user to the `ACTIVE` status is restricted, based on your role and the
    details of the previous status change.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `CLOSED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `CLOSED`
    | The user is permanently inactive.

    In general, the `CLOSED` status should be terminal.
    For exceptional cases, you can transition a user to other statuses, depending on your role and the
    details of the previous status change.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `SUSPENDED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `TERMINATED`
    | The user account is permanently closed.
    Use the `TERMINATED` state to comply with regulatory requirements, such as the requirement that a
    user account be irreversibly closed when it does not pass Know Your Customer (KYC) verification.

    *NOTE:* `TERMINATED` is a terminal status.
    You must have the Admin or Program Manager role to transition a user to the `TERMINATED` state.
    You cannot transition a user from `TERMINATED` to any other state.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*   +
    None
    | Cannot load funds, activate cards, or transact.

    *The user.active field:*   +
    `false`

    |===

    [NOTE]
    The Marqeta platform transitions a user's status in response to certain events.
    For example, a user in the `UNVERIFIED` status is transitioned to `ACTIVE` when the user passes KYC
    verification.

    Args:
        body (UserTransitionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserTransitionResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UserTransitionRequest | Unset = UNSET,
) -> Response[Any | UserTransitionResponse]:
    r"""Create user transition

     This endpoint enables you to change a user's status, depending on your role and the previous status
    change.
    By changing a user's status, you can control the user's capabilities and the setting of the
    `user.active` field.
    Do not set the value of the `user.active` field directly.

    [cols=\"2a,4a,3a\"]
    |===
    | The user.status Field | Description | User Limitations

    | `UNVERIFIED`
    | Initial status of a new user belonging to an account holder group where KYC is always required.

    *Allowable Transitions:*  +
    `ACTIVE`, `CLOSED`, `TERMINATED`
    | Cannot activate cards or load funds.

    *user.active Field:*  +
    `false`

    | `LIMITED`
    | Initial status of a new user belonging to an account holder group where KYC is conditionally
    required.

    *Allowable Transitions:*  +
    `ACTIVE`, `SUSPENDED`, `CLOSED`
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    *user.active Field:*  +
    `true`

    | `ACTIVE`
    | Status of a user who has passed KYC, or initial status of a new user belonging to an account
    holder group where KYC is never required.

    *Allowable Transitions:*  +
    `SUSPENDED`, `CLOSED`, `UNVERIFIED`
    | None.

    *user.active Field:*  +
    `true`

    | `SUSPENDED`
    | The user is temporarily inactive.

    Transitioning a suspended user to the `ACTIVE` status is restricted, based on your role and the
    details of the previous status change.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `CLOSED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `CLOSED`
    | The user is permanently inactive.

    In general, the `CLOSED` status should be terminal.
    For exceptional cases, you can transition a user to other statuses, depending on your role and the
    details of the previous status change.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `SUSPENDED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `TERMINATED`
    | The user account is permanently closed.
    Use the `TERMINATED` state to comply with regulatory requirements, such as the requirement that a
    user account be irreversibly closed when it does not pass Know Your Customer (KYC) verification.

    *NOTE:* `TERMINATED` is a terminal status.
    You must have the Admin or Program Manager role to transition a user to the `TERMINATED` state.
    You cannot transition a user from `TERMINATED` to any other state.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*   +
    None
    | Cannot load funds, activate cards, or transact.

    *The user.active field:*   +
    `false`

    |===

    [NOTE]
    The Marqeta platform transitions a user's status in response to certain events.
    For example, a user in the `UNVERIFIED` status is transitioned to `ACTIVE` when the user passes KYC
    verification.

    Args:
        body (UserTransitionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserTransitionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UserTransitionRequest | Unset = UNSET,
) -> Any | UserTransitionResponse | None:
    r"""Create user transition

     This endpoint enables you to change a user's status, depending on your role and the previous status
    change.
    By changing a user's status, you can control the user's capabilities and the setting of the
    `user.active` field.
    Do not set the value of the `user.active` field directly.

    [cols=\"2a,4a,3a\"]
    |===
    | The user.status Field | Description | User Limitations

    | `UNVERIFIED`
    | Initial status of a new user belonging to an account holder group where KYC is always required.

    *Allowable Transitions:*  +
    `ACTIVE`, `CLOSED`, `TERMINATED`
    | Cannot activate cards or load funds.

    *user.active Field:*  +
    `false`

    | `LIMITED`
    | Initial status of a new user belonging to an account holder group where KYC is conditionally
    required.

    *Allowable Transitions:*  +
    `ACTIVE`, `SUSPENDED`, `CLOSED`
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    *user.active Field:*  +
    `true`

    | `ACTIVE`
    | Status of a user who has passed KYC, or initial status of a new user belonging to an account
    holder group where KYC is never required.

    *Allowable Transitions:*  +
    `SUSPENDED`, `CLOSED`, `UNVERIFIED`
    | None.

    *user.active Field:*  +
    `true`

    | `SUSPENDED`
    | The user is temporarily inactive.

    Transitioning a suspended user to the `ACTIVE` status is restricted, based on your role and the
    details of the previous status change.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `CLOSED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `CLOSED`
    | The user is permanently inactive.

    In general, the `CLOSED` status should be terminal.
    For exceptional cases, you can transition a user to other statuses, depending on your role and the
    details of the previous status change.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*  +
    `ACTIVE`, `LIMITED`, `UNVERIFIED`, `SUSPENDED`, `TERMINATED`
    | Cannot activate cards, load funds, or transact.

    *user.active Field:*  +
    `false`

    | `TERMINATED`
    | The user account is permanently closed.
    Use the `TERMINATED` state to comply with regulatory requirements, such as the requirement that a
    user account be irreversibly closed when it does not pass Know Your Customer (KYC) verification.

    *NOTE:* `TERMINATED` is a terminal status.
    You must have the Admin or Program Manager role to transition a user to the `TERMINATED` state.
    You cannot transition a user from `TERMINATED` to any other state.
    Contact your Marqeta representative for more information.

    *Allowable Transitions:*   +
    None
    | Cannot load funds, activate cards, or transact.

    *The user.active field:*   +
    `false`

    |===

    [NOTE]
    The Marqeta platform transitions a user's status in response to certain events.
    For example, a user in the `UNVERIFIED` status is transitioned to `ACTIVE` when the user passes KYC
    verification.

    Args:
        body (UserTransitionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserTransitionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
