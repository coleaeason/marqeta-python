"""Ported from tests/card_products/test_card_products_create.py.

Tests the ``post_cardproducts`` endpoint, which returns a
``CardProductResponse``.
"""


CARD_PRODUCT_EXPECTED_ATTRIBUTES = ["token", "name", "start_date", "created_time"]

DEFAULT_TRANSACTION_CONTROLS = {
    "accepted_countries_token": "accept_us_only",
    "always_require_pin": False,
    "always_require_icc": False,
    "allow_gpa_auth": True,
    "require_card_not_present_card_security_code": False,
    "allow_mcc_group_authorization_controls": True,
    "allow_first_pin_set_via_financial_transaction": False,
    "ignore_card_suspended_state": False,
    "allow_chip_fallback": True,
    "allow_network_load": False,
    "allow_network_load_card_activation": False,
    "allow_quasi_cash": False,
    "enable_partial_auth_approval": True,
}


def verify_card_product_response(response, verify):
    for attribute in CARD_PRODUCT_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if attribute == "config":
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def verify_transaction_controls(controls, verify):
    for attribute, expected in verify.items():
        assert getattr(controls, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def card_product_body(name, start_date, transaction_controls=None, **overrides):
    body = {
        "token": "card_product_token",
        "name": name,
        "start_date": start_date,
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
        "config": {
            "transaction_controls": transaction_controls
            if transaction_controls is not None
            else DEFAULT_TRANSACTION_CONTROLS,
        },
    }
    body.update(overrides)
    return body


def test_create_verify_default_transaction_controls(api, client):
    """Verifies the default transaction controls for a card product."""

    product_details = {
        "name": "Default transaction card product",
        "start_date": "2019-02-01",
    }
    api.queue(
        "/cardproducts",
        card_product_body(product_details["name"], product_details["start_date"]),
        status_code=201,
    )

    card_product = client.post_cardproducts(data=product_details)

    verify_card_product_response(card_product, product_details)

    verify_transaction_controls(
        card_product.config.transaction_controls, DEFAULT_TRANSACTION_CONTROLS
    )


def test_create_allow_chip_fallback_false(api, client):
    """Verifies can set allow chip fallback to false."""

    controls = {**DEFAULT_TRANSACTION_CONTROLS, "allow_chip_fallback": False}
    product_details = {
        "name": "Chip fallback false",
        "start_date": "2019-02-01",
        "config": {"transaction_controls": {"allow_chip_fallback": False}},
    }
    api.queue(
        "/cardproducts",
        card_product_body(
            product_details["name"],
            product_details["start_date"],
            transaction_controls=controls,
        ),
        status_code=201,
    )

    card_product = client.post_cardproducts(data=product_details)

    verify_card_product_response(card_product, product_details)
    assert card_product.config.transaction_controls.allow_chip_fallback is False
