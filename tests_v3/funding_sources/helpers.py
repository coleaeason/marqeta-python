"""Shared helpers and response builders for the funding_sources suite."""

from __future__ import annotations

# --- ACH --------------------------------------------------------------------

ACH_EXPECTED_ATTRIBUTES = [
    "token",
    "active",
    "account_type",
    "name_on_account",
    "account_suffix",
    "created_time",
    "last_modified_time",
]


def verify_ach_response(response, verify):
    for attribute in ACH_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def ach_body(**overrides):
    body = {
        "token": "ach_token",
        "active": True,
        "account_type": "checking",
        "name_on_account": "Marqeta QE",
        "account_suffix": "4567",
        "verification_status": "VERIFICATION_PENDING",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


# --- Card holder addresses --------------------------------------------------

ADDRESS_EXPECTED_ATTRIBUTES = [
    "token",
    "first_name",
    "last_name",
    "address_1",
    "city",
    "state",
    "zip",
    "postal_code",
    "country",
    "created_time",
    "last_modified_time",
]


def verify_address_response(response, verify):
    for attribute in ADDRESS_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if not hasattr(response, attribute) or attribute in (
            "user_token",
            "business_token",
        ):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def address_body(**overrides):
    body = {
        "token": "address_token",
        "first_name": "Marqeta",
        "last_name": "QE",
        "address_1": "180 Grand Ave.",
        "city": "Oakland",
        "state": "CA",
        "zip": "94612",
        "postal_code": "94612",
        "country": "USA",
        "is_default_address": True,
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def card_holder_address_model():
    return {
        "first_name": "Marqeta",
        "last_name": "QE",
        "address_1": "180 Grand Ave.",
        "city": "Oakland",
        "state": "CA",
        "zip": "94612",
        "country": "USA",
    }


# --- Payment cards ----------------------------------------------------------

PAYMENT_CARD_EXPECTED_ATTRIBUTES = [
    "token",
    "active",
    "account_type",
    "account_suffix",
    "exp_date",
    "is_default_account",
    "type_",
    "created_time",
    "last_modified_time",
]


def verify_payment_card_response(response, verify):
    for attribute in PAYMENT_CARD_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def payment_card_body(**overrides):
    body = {
        "token": "payment_card_token",
        "active": True,
        "account_type": "visa",
        "account_suffix": "4113",
        "exp_date": "0323",
        "is_default_account": False,
        "type": "paymentcard",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


# --- Program funding sources ------------------------------------------------


def verify_program_funding_source_response(response, verify):
    for attribute in ["token", "name", "account", "created_time", "last_modified_time"]:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def program_body(**overrides):
    body = {
        "token": "program_token",
        "name": "qe_program",
        "account": "12345",
        "active": True,
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


# --- Program gateway funding sources ---------------------------------------


def verify_gateway_response(response, verify):
    for attribute in ["token", "name", "url", "created_time", "last_modified_time"]:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def gateway_body(**overrides):
    body = {
        "token": "gateway_token",
        "name": "qe_gateway",
        "url": "https://qe.marqeta.com",
        "account": "12345",
        "active": True,
        "basic_auth_username": "user",
        "basic_auth_password": "pass",
        "custom_header": {},
        "timeout_millis": 1000,
        "use_mtls": False,
        "version": "1.0",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def gateway_request():
    return {
        "name": "qe_gateway",
        "url": "https://qe.marqeta.com",
        "basic_auth_username": "user",
        "basic_auth_password": "pass",
    }


# --- Funding account list ---------------------------------------------------


def verify_funding_account_response(response, verify):
    for attribute, expected in verify.items():
        if not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def funding_account_body(**overrides):
    body = {
        "token": "funding_account_token",
        "active": True,
        "type": "ach",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def list_body(items):
    return {
        "count": len(items),
        "start_index": 0,
        "end_index": len(items) - 1 if items else 0,
        "is_more": False,
        "data": items,
    }
