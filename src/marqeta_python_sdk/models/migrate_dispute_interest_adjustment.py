from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.migrate_dispute_interest_adjustment_currency_code import MigrateDisputeInterestAdjustmentCurrencyCode

T = TypeVar("T", bound="MigrateDisputeInterestAdjustment")


@_attrs_define
class MigrateDisputeInterestAdjustment:
    """Represents an interest charge associated with (as of this writing) either a payment or dispute

    Attributes:
        amount (float): The fee amount.
        currency_code (MigrateDisputeInterestAdjustmentCurrencyCode): Valid three-digit
            link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217 currency code, window="_blank"]. Default:
            MigrateDisputeInterestAdjustmentCurrencyCode.USD.
        effective_date (datetime.datetime): Date and time when the dispute interest charge originally happened, in UTC.
    """

    amount: float
    effective_date: datetime.datetime
    currency_code: MigrateDisputeInterestAdjustmentCurrencyCode = MigrateDisputeInterestAdjustmentCurrencyCode.USD
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code.value

        effective_date = self.effective_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "effective_date": effective_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = MigrateDisputeInterestAdjustmentCurrencyCode(d.pop("currency_code"))

        effective_date = datetime.datetime.fromisoformat(d.pop("effective_date"))

        migrate_dispute_interest_adjustment = cls(
            amount=amount,
            currency_code=currency_code,
            effective_date=effective_date,
        )

        migrate_dispute_interest_adjustment.additional_properties = d
        return migrate_dispute_interest_adjustment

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
