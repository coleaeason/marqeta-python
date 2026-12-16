from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bank_transfer_transition_request_model_channel import BankTransferTransitionRequestModelChannel
from ..models.bank_transfer_transition_request_model_status import BankTransferTransitionRequestModelStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BankTransferTransitionRequestModel")


@_attrs_define
class BankTransferTransitionRequestModel:
    """
    Attributes:
        bank_transfer_token (str):
        channel (BankTransferTransitionRequestModelChannel):
        status (BankTransferTransitionRequestModelStatus):
        amount (float | Unset):
        batch_number (str | Unset):
        effective_date (datetime.datetime | Unset):
        program_reserve_token (str | Unset):
        reason (str | Unset):
        return_code (str | Unset):
        reversal_after_45_days (bool | Unset):
        token (str | Unset):
    """

    bank_transfer_token: str
    channel: BankTransferTransitionRequestModelChannel
    status: BankTransferTransitionRequestModelStatus
    amount: float | Unset = UNSET
    batch_number: str | Unset = UNSET
    effective_date: datetime.datetime | Unset = UNSET
    program_reserve_token: str | Unset = UNSET
    reason: str | Unset = UNSET
    return_code: str | Unset = UNSET
    reversal_after_45_days: bool | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bank_transfer_token = self.bank_transfer_token

        channel = self.channel.value

        status = self.status.value

        amount = self.amount

        batch_number = self.batch_number

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        program_reserve_token = self.program_reserve_token

        reason = self.reason

        return_code = self.return_code

        reversal_after_45_days = self.reversal_after_45_days

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bank_transfer_token": bank_transfer_token,
                "channel": channel,
                "status": status,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if batch_number is not UNSET:
            field_dict["batch_number"] = batch_number
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date
        if program_reserve_token is not UNSET:
            field_dict["program_reserve_token"] = program_reserve_token
        if reason is not UNSET:
            field_dict["reason"] = reason
        if return_code is not UNSET:
            field_dict["return_code"] = return_code
        if reversal_after_45_days is not UNSET:
            field_dict["reversal_after_45_days"] = reversal_after_45_days
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bank_transfer_token = d.pop("bank_transfer_token")

        channel = BankTransferTransitionRequestModelChannel(d.pop("channel"))

        status = BankTransferTransitionRequestModelStatus(d.pop("status"))

        amount = d.pop("amount", UNSET)

        batch_number = d.pop("batch_number", UNSET)

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.datetime | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.datetime.fromisoformat(_effective_date)

        program_reserve_token = d.pop("program_reserve_token", UNSET)

        reason = d.pop("reason", UNSET)

        return_code = d.pop("return_code", UNSET)

        reversal_after_45_days = d.pop("reversal_after_45_days", UNSET)

        token = d.pop("token", UNSET)

        bank_transfer_transition_request_model = cls(
            bank_transfer_token=bank_transfer_token,
            channel=channel,
            status=status,
            amount=amount,
            batch_number=batch_number,
            effective_date=effective_date,
            program_reserve_token=program_reserve_token,
            reason=reason,
            return_code=return_code,
            reversal_after_45_days=reversal_after_45_days,
            token=token,
        )

        bank_transfer_transition_request_model.additional_properties = d
        return bank_transfer_transition_request_model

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
