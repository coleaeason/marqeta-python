from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFraudView")


@_attrs_define
class NetworkFraudView:
    """Contains network-provided information about fraud determinations.

    Attributes:
        account_risk_score (str | Unset): _(Visa only)_ Account holder risk condition code evaluated by the card
            network.
            A higher score indicates a greater likelihood that the card number is compromised.
        account_risk_score_reason_code (str | Unset): _(Visa only)_ Unique code that describes the main driver of the
            `account_risk_score`.
        card_not_present_transaction_risk_score (str | Unset): _(Visa only)_ Visa-provided score ranking the risk of
            fraud for a card-not-present transaction.
            A higher score indicates higher risk.
            Useful for making authorization decisions.
        dii_score (str | Unset): Mastercard Digital Identity Insights risk score, where `0` indicates the lowest risk
            and `9` indicates the highest risk.
        dii_score_reason_code (str | Unset): Mastercard Digital Identity Insights risk score reason code, where `AA`
            indicates the lowest risk, and `ZZ` indicates the highest risk.
        transaction_account_attack_intelligence_score (str | Unset): _(Visa only)_ Visa-provided score ranking the risk
            of an account enumeration attack in a card-not-present transaction.
            A higher score indicates higher risk.
            A score of 00 indicates insufficient data to determine risk.
            Useful for making authorization decisions.
        transaction_risk_score (int | Unset): Network-provided risk score for the transaction.
            A higher score indicates higher risk.
            Useful for making authorization decisions.
        transaction_risk_score_reason_code (str | Unset): For Mastercard only.
            Unique code that describes the main driver of the `transaction_risk_score`.
        transaction_risk_score_reason_description (str | Unset): For Mastercard only.
            Description of the `transaction_risk_score_reason_code`.
    """

    account_risk_score: str | Unset = UNSET
    account_risk_score_reason_code: str | Unset = UNSET
    card_not_present_transaction_risk_score: str | Unset = UNSET
    dii_score: str | Unset = UNSET
    dii_score_reason_code: str | Unset = UNSET
    transaction_account_attack_intelligence_score: str | Unset = UNSET
    transaction_risk_score: int | Unset = UNSET
    transaction_risk_score_reason_code: str | Unset = UNSET
    transaction_risk_score_reason_description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_risk_score = self.account_risk_score

        account_risk_score_reason_code = self.account_risk_score_reason_code

        card_not_present_transaction_risk_score = self.card_not_present_transaction_risk_score

        dii_score = self.dii_score

        dii_score_reason_code = self.dii_score_reason_code

        transaction_account_attack_intelligence_score = self.transaction_account_attack_intelligence_score

        transaction_risk_score = self.transaction_risk_score

        transaction_risk_score_reason_code = self.transaction_risk_score_reason_code

        transaction_risk_score_reason_description = self.transaction_risk_score_reason_description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_risk_score is not UNSET:
            field_dict["account_risk_score"] = account_risk_score
        if account_risk_score_reason_code is not UNSET:
            field_dict["account_risk_score_reason_code"] = account_risk_score_reason_code
        if card_not_present_transaction_risk_score is not UNSET:
            field_dict["card_not_present_transaction_risk_score"] = card_not_present_transaction_risk_score
        if dii_score is not UNSET:
            field_dict["dii_score"] = dii_score
        if dii_score_reason_code is not UNSET:
            field_dict["dii_score_reason_code"] = dii_score_reason_code
        if transaction_account_attack_intelligence_score is not UNSET:
            field_dict["transaction_account_attack_intelligence_score"] = transaction_account_attack_intelligence_score
        if transaction_risk_score is not UNSET:
            field_dict["transaction_risk_score"] = transaction_risk_score
        if transaction_risk_score_reason_code is not UNSET:
            field_dict["transaction_risk_score_reason_code"] = transaction_risk_score_reason_code
        if transaction_risk_score_reason_description is not UNSET:
            field_dict["transaction_risk_score_reason_description"] = transaction_risk_score_reason_description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_risk_score = d.pop("account_risk_score", UNSET)

        account_risk_score_reason_code = d.pop("account_risk_score_reason_code", UNSET)

        card_not_present_transaction_risk_score = d.pop("card_not_present_transaction_risk_score", UNSET)

        dii_score = d.pop("dii_score", UNSET)

        dii_score_reason_code = d.pop("dii_score_reason_code", UNSET)

        transaction_account_attack_intelligence_score = d.pop("transaction_account_attack_intelligence_score", UNSET)

        transaction_risk_score = d.pop("transaction_risk_score", UNSET)

        transaction_risk_score_reason_code = d.pop("transaction_risk_score_reason_code", UNSET)

        transaction_risk_score_reason_description = d.pop("transaction_risk_score_reason_description", UNSET)

        network_fraud_view = cls(
            account_risk_score=account_risk_score,
            account_risk_score_reason_code=account_risk_score_reason_code,
            card_not_present_transaction_risk_score=card_not_present_transaction_risk_score,
            dii_score=dii_score,
            dii_score_reason_code=dii_score_reason_code,
            transaction_account_attack_intelligence_score=transaction_account_attack_intelligence_score,
            transaction_risk_score=transaction_risk_score,
            transaction_risk_score_reason_code=transaction_risk_score_reason_code,
            transaction_risk_score_reason_description=transaction_risk_score_reason_description,
        )

        network_fraud_view.additional_properties = d
        return network_fraud_view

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
