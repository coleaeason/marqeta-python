"""Verification helpers ported from the old ``tests/lib`` package.

The deprecated test suite kept a collection of ``verify_*`` helpers under
``tests/lib`` (which is not present in this repo). These reimplement the same
checks against the new client's pydantic response models.

Each helper takes a parsed response model plus a dict of expected values and
asserts that:

* every attribute in ``expected_attributes`` is set on the response, and
* every key in ``verify`` matches the corresponding attribute on the response.
"""

from __future__ import annotations

import typing


def assert_defined(response: typing.Any, attributes: list[str]) -> None:
    """Assert each named attribute is present and not ``None`` on ``response``."""

    for attribute in attributes:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )


def assert_matches(
    response: typing.Any,
    verify: dict[str, typing.Any],
    skip: tuple[str, ...] = (),
) -> None:
    """Assert each key in ``verify`` matches the attribute on ``response``."""

    for attribute, expected in verify.items():
        if attribute in skip:
            continue
        # ssn is masked by default in the original suite.
        if attribute == "ssn" and expected is not None:
            expected = "___________"
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


# --- Users -----------------------------------------------------------------

USER_EXPECTED_ATTRIBUTES = [
    "token",
    "active",
    "uses_parent_account",
    "corporate_card_holder",
    "created_time",
    "last_modified_time",
    "metadata",
    "account_holder_group_token",
    "status",
]


def verify_user(response: typing.Any, verify: dict[str, typing.Any]) -> None:
    """Verify a UserCardHolderResponse-like model."""

    assert_defined(response, USER_EXPECTED_ATTRIBUTES)
    assert_matches(response, verify)


# --- Card holder notes ------------------------------------------------------

NOTE_EXPECTED_ATTRIBUTES = [
    "token",
    "description",
    "created_by",
    "created_time",
    "last_modified_time",
]


def verify_user_note(response: typing.Any, verify: dict[str, typing.Any]) -> None:
    """Verify a CardholderNoteResponseModel-like model."""

    assert_defined(response, NOTE_EXPECTED_ATTRIBUTES)
    assert_matches(response, verify)


# --- Cards ------------------------------------------------------------------

CARD_EXPECTED_ATTRIBUTES = [
    "created_time",
    "last_modified_time",
    "token",
    "user_token",
    "card_product_token",
    "last_four",
    "pan",
    "expiration",
    "expiration_time",
    "barcode",
    "pin_is_set",
    "state",
    "state_reason",
    "fulfillment_status",
    "instrument_type",
    "expedite",
    "metadata",
]


def verify_card_response(response: typing.Any, verify: dict[str, typing.Any]) -> None:
    """Verify a CardResponse-like model."""

    assert_defined(response, CARD_EXPECTED_ATTRIBUTES)
    assert_matches(response, verify, skip=("funding_source_token",))
