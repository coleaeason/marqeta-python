"""Shared pytest fixtures for the v3 (clientele/OpenAPI) Marqeta client tests.

These tests are a 1:1 port of the integration tests under ``tests/`` (which
exercise the deprecated ``marqeta`` client) onto the new generated client in
``src/marqeta``.

The original tests were live integration tests that called a real Marqeta
sandbox. To make the port hermetic and runnable in CI, every HTTP call is
served by clientele's :class:`FakeHTTPBackend`: each test queues the JSON
responses the live API would have returned and then asserts the same things
the original test asserted.
"""

from __future__ import annotations

import json
import typing

import pytest
from clientele.api import exceptions as api_exceptions
from clientele.http import response as http_response
from clientele.http.fake_backend import FakeHTTPBackend

from src.marqeta import client as marqeta_client

# The exception the new client raises for non-2xx responses. The deprecated
# client raised ``marqeta.errors.MarqetaError``; this is the equivalent.
APIError = api_exceptions.APIException


def make_response(
    body: typing.Any = None,
    status_code: int = 200,
) -> http_response.Response:
    """Build a clientele ``Response`` with a JSON body."""

    if body is None:
        content = b""
    else:
        content = json.dumps(body).encode("utf-8")

    return http_response.Response(
        status_code=status_code,
        content=content,
        headers={"content-type": "application/json"},
    )


class FakeApi:
    """Thin wrapper around :class:`FakeHTTPBackend` for queueing responses.

    Responses are matched by substring against the request URL and consumed
    FIFO, mirroring how the real API would respond to a sequence of calls in
    an integration test.
    """

    def __init__(self, backend: FakeHTTPBackend) -> None:
        self._backend = backend

    def queue(
        self,
        path: str,
        body: typing.Any = None,
        status_code: int = 200,
    ) -> None:
        """Queue a successful (or arbitrary status) JSON response for ``path``."""

        self._backend.queue_response(path, make_response(body, status_code))

    def queue_error(
        self,
        path: str,
        status_code: int = 400,
        body: typing.Any = None,
    ) -> None:
        """Queue an error response for ``path``.

        The new client raises :class:`APIError` for any status code that is not
        in the endpoint's response map (i.e. any non-2xx), which is the
        equivalent of the old client raising ``MarqetaError``.
        """

        if body is None:
            body = {
                "error_code": str(status_code),
                "error_message": "error",
            }
        self._backend.queue_response(path, make_response(body, status_code))

    @property
    def requests(self) -> list[dict[str, typing.Any]]:
        """All captured requests (method, url, kwargs, response)."""

        return self._backend.requests

    def reset(self) -> None:
        """Clear queued responses and captured requests."""

        self._backend.reset()


@pytest.fixture
def api() -> typing.Iterator[FakeApi]:
    """Install a fresh :class:`FakeHTTPBackend` on the shared client.

    Yields a :class:`FakeApi` helper for queueing responses. The previous
    backend is restored after the test so the client module stays clean.
    """

    backend = FakeHTTPBackend()
    previous = marqeta_client.client.config.http_backend
    marqeta_client.client.config.http_backend = backend
    try:
        yield FakeApi(backend)
    finally:
        marqeta_client.client.config.http_backend = previous


@pytest.fixture
def client() -> typing.Any:
    """The generated client module (its decorated endpoint functions)."""

    return marqeta_client
