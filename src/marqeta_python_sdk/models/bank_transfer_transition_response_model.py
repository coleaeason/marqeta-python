from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bank_transfer_transition_response_model_channel import BankTransferTransitionResponseModelChannel
from ..models.bank_transfer_transition_response_model_status import BankTransferTransitionResponseModelStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BankTransferTransitionResponseModel")


@_attrs_define
class BankTransferTransitionResponseModel:
    """
    Attributes:
        bank_transfer_token (str):
        channel (BankTransferTransitionResponseModelChannel):
        status (BankTransferTransitionResponseModelStatus):
        amount (float | Unset):
        batch_number (str | Unset):
        created_time (datetime.datetime | Unset):
        effective_date (datetime.datetime | Unset):
        last_modified_time (datetime.datetime | Unset):
        program_reserve_token (str | Unset):
        reason (str | Unset):
        return_code (str | Unset):
        return_reason (str | Unset):
        reversal_after_45_days (bool | Unset):
        token (str | Unset):
        transaction_jit_token (str | Unset):
        transaction_token (str | Unset):
    """

    bank_transfer_token: str
    channel: BankTransferTransitionResponseModelChannel
    status: BankTransferTransitionResponseModelStatus
    amount: float | Unset = UNSET
    batch_number: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    effective_date: datetime.datetime | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    program_reserve_token: str | Unset = UNSET
    reason: str | Unset = UNSET
    return_code: str | Unset = UNSET
    return_reason: str | Unset = UNSET
    reversal_after_45_days: bool | Unset = UNSET
    token: str | Unset = UNSET
    transaction_jit_token: str | Unset = UNSET
    transaction_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bank_transfer_token = self.bank_transfer_token

        channel = self.channel.value

        status = self.status.value

        amount = self.amount

        batch_number = self.batch_number

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        program_reserve_token = self.program_reserve_token

        reason = self.reason

        return_code = self.return_code

        return_reason = self.return_reason

        reversal_after_45_days = self.reversal_after_45_days

        token = self.token

        transaction_jit_token = self.transaction_jit_token

        transaction_token = self.transaction_token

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
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if program_reserve_token is not UNSET:
            field_dict["program_reserve_token"] = program_reserve_token
        if reason is not UNSET:
            field_dict["reason"] = reason
        if return_code is not UNSET:
            field_dict["return_code"] = return_code
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
        if reversal_after_45_days is not UNSET:
            field_dict["reversal_after_45_days"] = reversal_after_45_days
        if token is not UNSET:
            field_dict["token"] = token
        if transaction_jit_token is not UNSET:
            field_dict["transaction_jit_token"] = transaction_jit_token
        if transaction_token is not UNSET:
            field_dict["transaction_token"] = transaction_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bank_transfer_token = d.pop("bank_transfer_token")

        channel = BankTransferTransitionResponseModelChannel(d.pop("channel"))

        status = BankTransferTransitionResponseModelStatus(d.pop("status"))

        amount = d.pop("amount", UNSET)

        batch_number = d.pop("batch_number", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.datetime | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.datetime.fromisoformat(_effective_date)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        program_reserve_token = d.pop("program_reserve_token", UNSET)

        reason = d.pop("reason", UNSET)

        return_code = d.pop("return_code", UNSET)

        return_reason = d.pop("return_reason", UNSET)

        reversal_after_45_days = d.pop("reversal_after_45_days", UNSET)

        token = d.pop("token", UNSET)

        transaction_jit_token = d.pop("transaction_jit_token", UNSET)

        transaction_token = d.pop("transaction_token", UNSET)

        bank_transfer_transition_response_model = cls(
            bank_transfer_token=bank_transfer_token,
            channel=channel,
            status=status,
            amount=amount,
            batch_number=batch_number,
            created_time=created_time,
            effective_date=effective_date,
            last_modified_time=last_modified_time,
            program_reserve_token=program_reserve_token,
            reason=reason,
            return_code=return_code,
            return_reason=return_reason,
            reversal_after_45_days=reversal_after_45_days,
            token=token,
            transaction_jit_token=transaction_jit_token,
            transaction_token=transaction_token,
        )

        bank_transfer_transition_response_model.additional_properties = d
        return bank_transfer_transition_response_model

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
