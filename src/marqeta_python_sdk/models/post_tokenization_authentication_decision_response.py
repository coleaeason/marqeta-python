from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.post_tokenization_authentication_decision_response_status import (
    PostTokenizationAuthenticationDecisionResponseStatus,
)

T = TypeVar("T", bound="PostTokenizationAuthenticationDecisionResponse")


@_attrs_define
class PostTokenizationAuthenticationDecisionResponse:
    """
    Attributes:
        message (str): Human-readable description of the outcome. Example: Authentication decision recorded and
            forwarded to Mastercard.
        status (PostTokenizationAuthenticationDecisionResponseStatus): Indicates if the operation was successful.
            Example: SUCCESS.
    """

    message: str
    status: PostTokenizationAuthenticationDecisionResponseStatus

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        status = PostTokenizationAuthenticationDecisionResponseStatus(d.pop("status"))

        post_tokenization_authentication_decision_response = cls(
            message=message,
            status=status,
        )

        return post_tokenization_authentication_decision_response
