"""Ported from tests/users/test_users_ssn.py.

Tests the ``get_users_token_ssn`` endpoint, which returns an
``SsnResponseModel``.
"""


def ssn_body(ssn=""):
    # nin/sin/ssn/tin are typed as required strings on SsnResponseModel; the
    # endpoint can return multiple id types, so we only populate ssn and leave
    # the rest empty. A missing ssn is represented by an empty string.
    return {"nin": "", "sin": "", "ssn": ssn, "tin": ""}


def test_ssn(api, client):
    """Retrieves a (masked, last-4) ssn from a user that has one."""

    full_ssn = "123456789"
    api.queue("/users/u1/ssn", ssn_body(ssn=full_ssn[5:9]))

    ssn = client.get_users_token_ssn(token="u1")

    assert ssn.ssn == full_ssn[5:9], "Last 4 of SSN was not seen"


def test_ssn_undefined(api, client):
    """Retrieves a ssn from a user that does not have a ssn."""

    api.queue("/users/u1/ssn", ssn_body(ssn=""))

    ssn = client.get_users_token_ssn(token="u1")

    assert not ssn.ssn, "Missing SSN not handled properly"


def test_ssn_full(api, client):
    """Retrieves a full ssn."""

    full_ssn = "123456789"
    api.queue("/users/u1/ssn", ssn_body(ssn=full_ssn))

    ssn = client.get_users_token_ssn(token="u1", full_ssn=True)

    assert ssn.ssn == full_ssn, "Full SSN was not seen"
