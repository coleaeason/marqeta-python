from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.card_holder_model import CardHolderModel
from ...models.user_card_holder_response import UserCardHolderResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CardHolderModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UserCardHolderResponse | None:
    if response.status_code == 201:
        response_201 = UserCardHolderResponse.from_dict(response.json())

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
) -> Response[Any | UserCardHolderResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderModel | Unset = UNSET,
) -> Response[Any | UserCardHolderResponse]:
    r"""Create user

     This endpoint enables you to create a user.
    A new user's initial status depends on the <</core-api/kyc-verification, Know Your Customer (KYC)
    requirements>> of the program or associated <</core-api/account-holder-groups, account holder
    group>>.

    [cols=\"1,1,1,1\"]
    |===
    | KYC Required | Initial User Status | User Active on Creation | User Limitations

    | Always
    | `UNVERIFIED`
    | Optional
    | Cannot load funds; cannot activate cards.

    | Conditionally
    | `LIMITED`
    | Optional
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    | Never
    | `ACTIVE`
    | Required
    | None.
    |===

    [NOTE]
    Use the `/usertransitions` endpoints to transition user resources between statuses and to view the
    history of a user's status.
    Do not set the value of the `user.active` field directly.
    For more information on status changes, see <</core-api/user-transitions#postUsertransitions, Create
    User Transition>>.

    To perform KYC verification on users, the user object must have the following fields configured:

    * `first_name` (legal first name only, no prefixes)
    * `last_name` (legal last name only, no suffixes)
    * `address1` (cannot be a PO Box)
    * `city`
    * `state`
    * `postal_code`
    * `country`
    * `birth_date`
    * `identifications`
    * `phone` (required in some cases)
    * `email` (required in some cases)

    [NOTE]
    The `identifications` requirement depends on your program's configuration.
    To determine if you should provide a full or abbreviated identification number, contact your Marqeta
    representative.
    KYC verification requires the full Social Security Number (SSN) or Individual Taxpayer
    Identification Number (ITIN) of the user.

    To create a child user, you must identify the parent user or business and determine whether the
    child user shares an account with the parent.

    The parent must be an existing user or business.
    On the child user, set the `parent_token` field to the value of the parent's `token` field.
    If either the parent or the grandparent is a business, a `business_token` field is added to the
    user.
    This field's value is set to the token of either the parent or grandparent (whichever is the
    business).

    The `uses_parent_account` field determines whether the child shares balances with the parent
    (`true`) or whether the child balances are independent of the parent (`false`).
    If you do not specify a value for `uses_parent_account`, it is set to `false` by default (the user
    does not share the parent's balance) and returned in the response body.
    This field cannot be updated, so you must decide upon creation whether the child user shares the
    parent balance.

    Sharing an account with a parent user affects how the child user interacts with cards as follows:

    * A child user cannot spend funds if its parent is not active.
    * An active child user can activate cards, whether the parent is active or not.

    Args:
        body (CardHolderModel | Unset): Contains information about a cardholder.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderResponse]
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
    body: CardHolderModel | Unset = UNSET,
) -> Any | UserCardHolderResponse | None:
    r"""Create user

     This endpoint enables you to create a user.
    A new user's initial status depends on the <</core-api/kyc-verification, Know Your Customer (KYC)
    requirements>> of the program or associated <</core-api/account-holder-groups, account holder
    group>>.

    [cols=\"1,1,1,1\"]
    |===
    | KYC Required | Initial User Status | User Active on Creation | User Limitations

    | Always
    | `UNVERIFIED`
    | Optional
    | Cannot load funds; cannot activate cards.

    | Conditionally
    | `LIMITED`
    | Optional
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    | Never
    | `ACTIVE`
    | Required
    | None.
    |===

    [NOTE]
    Use the `/usertransitions` endpoints to transition user resources between statuses and to view the
    history of a user's status.
    Do not set the value of the `user.active` field directly.
    For more information on status changes, see <</core-api/user-transitions#postUsertransitions, Create
    User Transition>>.

    To perform KYC verification on users, the user object must have the following fields configured:

    * `first_name` (legal first name only, no prefixes)
    * `last_name` (legal last name only, no suffixes)
    * `address1` (cannot be a PO Box)
    * `city`
    * `state`
    * `postal_code`
    * `country`
    * `birth_date`
    * `identifications`
    * `phone` (required in some cases)
    * `email` (required in some cases)

    [NOTE]
    The `identifications` requirement depends on your program's configuration.
    To determine if you should provide a full or abbreviated identification number, contact your Marqeta
    representative.
    KYC verification requires the full Social Security Number (SSN) or Individual Taxpayer
    Identification Number (ITIN) of the user.

    To create a child user, you must identify the parent user or business and determine whether the
    child user shares an account with the parent.

    The parent must be an existing user or business.
    On the child user, set the `parent_token` field to the value of the parent's `token` field.
    If either the parent or the grandparent is a business, a `business_token` field is added to the
    user.
    This field's value is set to the token of either the parent or grandparent (whichever is the
    business).

    The `uses_parent_account` field determines whether the child shares balances with the parent
    (`true`) or whether the child balances are independent of the parent (`false`).
    If you do not specify a value for `uses_parent_account`, it is set to `false` by default (the user
    does not share the parent's balance) and returned in the response body.
    This field cannot be updated, so you must decide upon creation whether the child user shares the
    parent balance.

    Sharing an account with a parent user affects how the child user interacts with cards as follows:

    * A child user cannot spend funds if its parent is not active.
    * An active child user can activate cards, whether the parent is active or not.

    Args:
        body (CardHolderModel | Unset): Contains information about a cardholder.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderModel | Unset = UNSET,
) -> Response[Any | UserCardHolderResponse]:
    r"""Create user

     This endpoint enables you to create a user.
    A new user's initial status depends on the <</core-api/kyc-verification, Know Your Customer (KYC)
    requirements>> of the program or associated <</core-api/account-holder-groups, account holder
    group>>.

    [cols=\"1,1,1,1\"]
    |===
    | KYC Required | Initial User Status | User Active on Creation | User Limitations

    | Always
    | `UNVERIFIED`
    | Optional
    | Cannot load funds; cannot activate cards.

    | Conditionally
    | `LIMITED`
    | Optional
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    | Never
    | `ACTIVE`
    | Required
    | None.
    |===

    [NOTE]
    Use the `/usertransitions` endpoints to transition user resources between statuses and to view the
    history of a user's status.
    Do not set the value of the `user.active` field directly.
    For more information on status changes, see <</core-api/user-transitions#postUsertransitions, Create
    User Transition>>.

    To perform KYC verification on users, the user object must have the following fields configured:

    * `first_name` (legal first name only, no prefixes)
    * `last_name` (legal last name only, no suffixes)
    * `address1` (cannot be a PO Box)
    * `city`
    * `state`
    * `postal_code`
    * `country`
    * `birth_date`
    * `identifications`
    * `phone` (required in some cases)
    * `email` (required in some cases)

    [NOTE]
    The `identifications` requirement depends on your program's configuration.
    To determine if you should provide a full or abbreviated identification number, contact your Marqeta
    representative.
    KYC verification requires the full Social Security Number (SSN) or Individual Taxpayer
    Identification Number (ITIN) of the user.

    To create a child user, you must identify the parent user or business and determine whether the
    child user shares an account with the parent.

    The parent must be an existing user or business.
    On the child user, set the `parent_token` field to the value of the parent's `token` field.
    If either the parent or the grandparent is a business, a `business_token` field is added to the
    user.
    This field's value is set to the token of either the parent or grandparent (whichever is the
    business).

    The `uses_parent_account` field determines whether the child shares balances with the parent
    (`true`) or whether the child balances are independent of the parent (`false`).
    If you do not specify a value for `uses_parent_account`, it is set to `false` by default (the user
    does not share the parent's balance) and returned in the response body.
    This field cannot be updated, so you must decide upon creation whether the child user shares the
    parent balance.

    Sharing an account with a parent user affects how the child user interacts with cards as follows:

    * A child user cannot spend funds if its parent is not active.
    * An active child user can activate cards, whether the parent is active or not.

    Args:
        body (CardHolderModel | Unset): Contains information about a cardholder.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserCardHolderResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderModel | Unset = UNSET,
) -> Any | UserCardHolderResponse | None:
    r"""Create user

     This endpoint enables you to create a user.
    A new user's initial status depends on the <</core-api/kyc-verification, Know Your Customer (KYC)
    requirements>> of the program or associated <</core-api/account-holder-groups, account holder
    group>>.

    [cols=\"1,1,1,1\"]
    |===
    | KYC Required | Initial User Status | User Active on Creation | User Limitations

    | Always
    | `UNVERIFIED`
    | Optional
    | Cannot load funds; cannot activate cards.

    | Conditionally
    | `LIMITED`
    | Optional
    | Restricted by rules in `accountholdergroups.pre_kyc_controls`.

    | Never
    | `ACTIVE`
    | Required
    | None.
    |===

    [NOTE]
    Use the `/usertransitions` endpoints to transition user resources between statuses and to view the
    history of a user's status.
    Do not set the value of the `user.active` field directly.
    For more information on status changes, see <</core-api/user-transitions#postUsertransitions, Create
    User Transition>>.

    To perform KYC verification on users, the user object must have the following fields configured:

    * `first_name` (legal first name only, no prefixes)
    * `last_name` (legal last name only, no suffixes)
    * `address1` (cannot be a PO Box)
    * `city`
    * `state`
    * `postal_code`
    * `country`
    * `birth_date`
    * `identifications`
    * `phone` (required in some cases)
    * `email` (required in some cases)

    [NOTE]
    The `identifications` requirement depends on your program's configuration.
    To determine if you should provide a full or abbreviated identification number, contact your Marqeta
    representative.
    KYC verification requires the full Social Security Number (SSN) or Individual Taxpayer
    Identification Number (ITIN) of the user.

    To create a child user, you must identify the parent user or business and determine whether the
    child user shares an account with the parent.

    The parent must be an existing user or business.
    On the child user, set the `parent_token` field to the value of the parent's `token` field.
    If either the parent or the grandparent is a business, a `business_token` field is added to the
    user.
    This field's value is set to the token of either the parent or grandparent (whichever is the
    business).

    The `uses_parent_account` field determines whether the child shares balances with the parent
    (`true`) or whether the child balances are independent of the parent (`false`).
    If you do not specify a value for `uses_parent_account`, it is set to `false` by default (the user
    does not share the parent's balance) and returned in the response body.
    This field cannot be updated, so you must decide upon creation whether the child user shares the
    parent balance.

    Sharing an account with a parent user affects how the child user interacts with cards as follows:

    * A child user cannot spend funds if its parent is not active.
    * An active child user can activate cards, whether the parent is active or not.

    Args:
        body (CardHolderModel | Unset): Contains information about a cardholder.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserCardHolderResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
