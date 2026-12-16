from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.apr_schedule_entry_response_type import AprScheduleEntryResponseType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AprScheduleEntryResponse")


@_attrs_define
class AprScheduleEntryResponse:
    """
    Attributes:
        value (float): Percentage value of the APR.

            If the APR type is `FIXED`, this is the value of the fixed rate.
            If the APR type is `VARIABLE`, the value is calculated by adding the margin to the prime rate that was stored on
            Marqeta's credit platform when your credit program was created.

            When backdating an APR, this value cannot be greater than the value of the effective APR on the backdated date.
        apply_next_cycle (bool | Unset): Whether the APR is ignored for the current billing cycle and applied on the
            next. Default: False.
        effective_date (datetime.datetime | Unset): Date and time when the APR goes into effect, in UTC.
        margin (float | Unset): Number of percentage points added to the prime rate, used to calculate a variable value.

            Used for variable values only.
        type_ (AprScheduleEntryResponseType | Unset): Indicates whether the APR value is fixed or variable. Default:
            AprScheduleEntryResponseType.FIXED.
    """

    value: float
    apply_next_cycle: bool | Unset = False
    effective_date: datetime.datetime | Unset = UNSET
    margin: float | Unset = UNSET
    type_: AprScheduleEntryResponseType | Unset = AprScheduleEntryResponseType.FIXED
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        apply_next_cycle = self.apply_next_cycle

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        margin = self.margin

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
            }
        )
        if apply_next_cycle is not UNSET:
            field_dict["apply_next_cycle"] = apply_next_cycle
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date
        if margin is not UNSET:
            field_dict["margin"] = margin
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        apply_next_cycle = d.pop("apply_next_cycle", UNSET)

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.datetime | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.datetime.fromisoformat(_effective_date)

        margin = d.pop("margin", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: AprScheduleEntryResponseType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = AprScheduleEntryResponseType(_type_)

        apr_schedule_entry_response = cls(
            value=value,
            apply_next_cycle=apply_next_cycle,
            effective_date=effective_date,
            margin=margin,
            type_=type_,
        )

        apr_schedule_entry_response.additional_properties = d
        return apr_schedule_entry_response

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
