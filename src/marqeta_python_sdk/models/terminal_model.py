from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.terminal_model_special_condition_indicator import TerminalModelSpecialConditionIndicator
from ..models.terminal_model_transaction_initiated_by import TerminalModelTransactionInitiatedBy
from ..models.terminal_model_transaction_initiated_category import TerminalModelTransactionInitiatedCategory
from ..types import UNSET, Unset

T = TypeVar("T", bound="TerminalModel")


@_attrs_define
class TerminalModel:
    """Contains information about the point of sale, including details on how the card was presented.

    Returned if provided by the card network, and the request uses Transaction Model v1 of the Marqeta Core API.
    Not returned for Transaction Model v2 requests.

        Attributes:
            card_presence (str | Unset): Indicates whether the card was present during the transaction.
            cardholder_presence (str | Unset): Indicates whether the cardholder was present during the transaction.
            partial_approval_capable (str | Unset): Indicates whether the card acceptor or terminal supports partial-
                approval transactions.
            pin_present (str | Unset): Indicates whether the cardholder entered a PIN during the transaction.
            special_condition_indicator (TerminalModelSpecialConditionIndicator | Unset): Indicates a higher-risk operation,
                such as a quasi-cash or cryptocurrency transaction.

                These transactions typically involve non-financial institutions.
            tid (str | Unset): Card acceptor or terminal identification number.
            transaction_initiated_by (TerminalModelTransactionInitiatedBy | Unset): Specifies the initiator of the
                transaction.
            transaction_initiated_category (TerminalModelTransactionInitiatedCategory | Unset): Specifies the category of a
                point-of-sale transaction.
    """

    card_presence: str | Unset = UNSET
    cardholder_presence: str | Unset = UNSET
    partial_approval_capable: str | Unset = UNSET
    pin_present: str | Unset = UNSET
    special_condition_indicator: TerminalModelSpecialConditionIndicator | Unset = UNSET
    tid: str | Unset = UNSET
    transaction_initiated_by: TerminalModelTransactionInitiatedBy | Unset = UNSET
    transaction_initiated_category: TerminalModelTransactionInitiatedCategory | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_presence = self.card_presence

        cardholder_presence = self.cardholder_presence

        partial_approval_capable = self.partial_approval_capable

        pin_present = self.pin_present

        special_condition_indicator: str | Unset = UNSET
        if not isinstance(self.special_condition_indicator, Unset):
            special_condition_indicator = self.special_condition_indicator.value

        tid = self.tid

        transaction_initiated_by: str | Unset = UNSET
        if not isinstance(self.transaction_initiated_by, Unset):
            transaction_initiated_by = self.transaction_initiated_by.value

        transaction_initiated_category: str | Unset = UNSET
        if not isinstance(self.transaction_initiated_category, Unset):
            transaction_initiated_category = self.transaction_initiated_category.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_presence is not UNSET:
            field_dict["card_presence"] = card_presence
        if cardholder_presence is not UNSET:
            field_dict["cardholder_presence"] = cardholder_presence
        if partial_approval_capable is not UNSET:
            field_dict["partial_approval_capable"] = partial_approval_capable
        if pin_present is not UNSET:
            field_dict["pin_present"] = pin_present
        if special_condition_indicator is not UNSET:
            field_dict["special_condition_indicator"] = special_condition_indicator
        if tid is not UNSET:
            field_dict["tid"] = tid
        if transaction_initiated_by is not UNSET:
            field_dict["transaction_initiated_by"] = transaction_initiated_by
        if transaction_initiated_category is not UNSET:
            field_dict["transaction_initiated_category"] = transaction_initiated_category

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_presence = d.pop("card_presence", UNSET)

        cardholder_presence = d.pop("cardholder_presence", UNSET)

        partial_approval_capable = d.pop("partial_approval_capable", UNSET)

        pin_present = d.pop("pin_present", UNSET)

        _special_condition_indicator = d.pop("special_condition_indicator", UNSET)
        special_condition_indicator: TerminalModelSpecialConditionIndicator | Unset
        if isinstance(_special_condition_indicator, Unset):
            special_condition_indicator = UNSET
        else:
            special_condition_indicator = TerminalModelSpecialConditionIndicator(_special_condition_indicator)

        tid = d.pop("tid", UNSET)

        _transaction_initiated_by = d.pop("transaction_initiated_by", UNSET)
        transaction_initiated_by: TerminalModelTransactionInitiatedBy | Unset
        if isinstance(_transaction_initiated_by, Unset):
            transaction_initiated_by = UNSET
        else:
            transaction_initiated_by = TerminalModelTransactionInitiatedBy(_transaction_initiated_by)

        _transaction_initiated_category = d.pop("transaction_initiated_category", UNSET)
        transaction_initiated_category: TerminalModelTransactionInitiatedCategory | Unset
        if isinstance(_transaction_initiated_category, Unset):
            transaction_initiated_category = UNSET
        else:
            transaction_initiated_category = TerminalModelTransactionInitiatedCategory(_transaction_initiated_category)

        terminal_model = cls(
            card_presence=card_presence,
            cardholder_presence=cardholder_presence,
            partial_approval_capable=partial_approval_capable,
            pin_present=pin_present,
            special_condition_indicator=special_condition_indicator,
            tid=tid,
            transaction_initiated_by=transaction_initiated_by,
            transaction_initiated_category=transaction_initiated_category,
        )

        terminal_model.additional_properties = d
        return terminal_model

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
