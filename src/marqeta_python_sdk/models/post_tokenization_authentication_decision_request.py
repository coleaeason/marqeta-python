from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.post_tokenization_authentication_decision_request_authentication_method import (
    PostTokenizationAuthenticationDecisionRequestAuthenticationMethod,
)
from ..models.post_tokenization_authentication_decision_request_decision import (
    PostTokenizationAuthenticationDecisionRequestDecision,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostTokenizationAuthenticationDecisionRequest")


@_attrs_define
class PostTokenizationAuthenticationDecisionRequest:
    """
    Attributes:
        authentication_method (PostTokenizationAuthenticationDecisionRequestAuthenticationMethod): Authentication method
            used to verify the cardholder. Example: Issuer Application.
        decision (PostTokenizationAuthenticationDecisionRequestDecision): Issuer decision after cardholder
            authentication. Example: SUCCESS.
        token_unique_reference (str): Unique identifier of the token allocated to the card. Example:
            DWSPMC00000000010906a349d9ca4eb1a4d53e3c90a11d9c.
        auth_request_correlation_id (str | Unset): Correlates multiple authentication requests. Example:
            550e8400-e29b-41d4-a716-446655440000.
        comment_text (str | Unset): Optional comment related to the decision. Example: Cardholder authentication
            performed post tokenization.
    """

    authentication_method: PostTokenizationAuthenticationDecisionRequestAuthenticationMethod
    decision: PostTokenizationAuthenticationDecisionRequestDecision
    token_unique_reference: str
    auth_request_correlation_id: str | Unset = UNSET
    comment_text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        authentication_method = self.authentication_method.value

        decision = self.decision.value

        token_unique_reference = self.token_unique_reference

        auth_request_correlation_id = self.auth_request_correlation_id

        comment_text = self.comment_text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "authenticationMethod": authentication_method,
                "decision": decision,
                "tokenUniqueReference": token_unique_reference,
            }
        )
        if auth_request_correlation_id is not UNSET:
            field_dict["authRequestCorrelationId"] = auth_request_correlation_id
        if comment_text is not UNSET:
            field_dict["commentText"] = comment_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authentication_method = PostTokenizationAuthenticationDecisionRequestAuthenticationMethod(
            d.pop("authenticationMethod")
        )

        decision = PostTokenizationAuthenticationDecisionRequestDecision(d.pop("decision"))

        token_unique_reference = d.pop("tokenUniqueReference")

        auth_request_correlation_id = d.pop("authRequestCorrelationId", UNSET)

        comment_text = d.pop("commentText", UNSET)

        post_tokenization_authentication_decision_request = cls(
            authentication_method=authentication_method,
            decision=decision,
            token_unique_reference=token_unique_reference,
            auth_request_correlation_id=auth_request_correlation_id,
            comment_text=comment_text,
        )

        return post_tokenization_authentication_decision_request
