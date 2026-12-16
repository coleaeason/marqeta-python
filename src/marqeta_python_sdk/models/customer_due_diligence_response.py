from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CustomerDueDiligenceResponse")


@_attrs_define
class CustomerDueDiligenceResponse:
    """
    Attributes:
        account_token (str):
        answer (str):
        bank (str):
        question (str):
        token (str):
        type_ (str):
    """

    account_token: str
    answer: str
    bank: str
    question: str
    token: str
    type_: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        answer = self.answer

        bank = self.bank

        question = self.question

        token = self.token

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "answer": answer,
                "bank": bank,
                "question": question,
                "token": token,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        answer = d.pop("answer")

        bank = d.pop("bank")

        question = d.pop("question")

        token = d.pop("token")

        type_ = d.pop("type")

        customer_due_diligence_response = cls(
            account_token=account_token,
            answer=answer,
            bank=bank,
            question=question,
            token=token,
            type_=type_,
        )

        customer_due_diligence_response.additional_properties = d
        return customer_due_diligence_response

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
