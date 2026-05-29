"""Ported from tests/businesses/test_businesses_create.py.

Tests the ``post_businesses`` endpoint, which returns a
``BusinessCardHolderResponse``.
"""


BUSINESS_EXPECTED_ATTRIBUTES = [
    "token",
    "active",
    "created_time",
    "last_modified_time",
    "metadata",
    "account_holder_group_token",
    "status",
]


def verify_business(response, verify):
    for attribute in BUSINESS_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )

    for attribute, expected in verify.items():
        if attribute == "office_location":
            # office_location is a nested model; compare field by field.
            location = response.office_location
            for key, value in expected.items():
                assert getattr(location, key) == value, (
                    f"office_location.{key} does not match the expected value"
                )
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def business_body(**overrides):
    body = {
        "token": "biz_token",
        "active": True,
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
        "metadata": {},
        "account_holder_group_token": "DEFAULT_AHG",
        "status": "ACTIVE",
    }
    body.update(overrides)
    return body


def test_business_create_empty(api, client):
    """Creates a business with an empty card holder model."""

    request = {}
    api.queue("/businesses", business_body(), status_code=201)

    business = client.post_businesses(data=request)

    verify_business(business, request)


def test_business_create_basic(api, client):
    """Creates a business with basic information."""

    request = {
        "business_name_legal": "qe_test_company",
        "office_location": {
            "address1": "3200 Grand Ave.",
            "city": "Oakland",
            "state": "CA",
            "zip": "94612",
        },
    }
    api.queue(
        "/businesses",
        business_body(
            business_name_legal="qe_test_company",
            office_location={
                "address1": "3200 Grand Ave.",
                "address2": "",
                "city": "Oakland",
                "state": "CA",
                "zip": "94612",
                "postal_code": "94612",
                "country": "USA",
            },
        ),
        status_code=201,
    )

    business = client.post_businesses(data=request)

    verify_business(business, request)
