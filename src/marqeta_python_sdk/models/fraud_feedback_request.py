from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fraud_feedback_request_actor import FraudFeedbackRequestActor
from ..models.fraud_feedback_request_status import FraudFeedbackRequestStatus

T = TypeVar("T", bound="FraudFeedbackRequest")


@_attrs_define
class FraudFeedbackRequest:
    """of the fraud object

    Attributes:
        actor (FraudFeedbackRequestActor): This is the party making a call.
        amount (str):
        is_fraud (bool):
        status (FraudFeedbackRequestStatus): This is the value of the status of the fraud.
        transaction_token (str):
    """

    actor: FraudFeedbackRequestActor
    amount: str
    is_fraud: bool
    status: FraudFeedbackRequestStatus
    transaction_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        actor = self.actor.value

        amount = self.amount

        is_fraud = self.is_fraud

        status = self.status.value

        transaction_token = self.transaction_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actor": actor,
                "amount": amount,
                "is_fraud": is_fraud,
                "status": status,
                "transaction_token": transaction_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        actor = FraudFeedbackRequestActor(d.pop("actor"))

        amount = d.pop("amount")

        is_fraud = d.pop("is_fraud")

        status = FraudFeedbackRequestStatus(d.pop("status"))

        transaction_token = d.pop("transaction_token")

        fraud_feedback_request = cls(
            actor=actor,
            amount=amount,
            is_fraud=is_fraud,
            status=status,
            transaction_token=transaction_token,
        )

        fraud_feedback_request.additional_properties = d
        return fraud_feedback_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
