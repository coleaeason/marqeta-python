from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bank_transfer_request_model_channel import BankTransferRequestModelChannel
from ..models.bank_transfer_request_model_standard_entry_class_code import (
    BankTransferRequestModelStandardEntryClassCode,
)
from ..models.bank_transfer_request_model_transfer_speed import BankTransferRequestModelTransferSpeed
from ..models.bank_transfer_request_model_type import BankTransferRequestModelType
from ..types import UNSET, Unset

T = TypeVar("T", bound="BankTransferRequestModel")


@_attrs_define
class BankTransferRequestModel:
    """
    Attributes:
        amount (float):
        funding_source_token (str):
        type_ (BankTransferRequestModelType):
        channel (BankTransferRequestModelChannel | Unset): default = API
        created_by (str | Unset):
        currency_code (str | Unset): default = USD
        memo (str | Unset):
        standard_entry_class_code (BankTransferRequestModelStandardEntryClassCode | Unset):
        statement_descriptor (str | Unset):
        token (str | Unset):
        transfer_speed (BankTransferRequestModelTransferSpeed | Unset): default = STANDARD
    """

    amount: float
    funding_source_token: str
    type_: BankTransferRequestModelType
    channel: BankTransferRequestModelChannel | Unset = UNSET
    created_by: str | Unset = UNSET
    currency_code: str | Unset = UNSET
    memo: str | Unset = UNSET
    standard_entry_class_code: BankTransferRequestModelStandardEntryClassCode | Unset = UNSET
    statement_descriptor: str | Unset = UNSET
    token: str | Unset = UNSET
    transfer_speed: BankTransferRequestModelTransferSpeed | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        funding_source_token = self.funding_source_token

        type_ = self.type_.value

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        created_by = self.created_by

        currency_code = self.currency_code

        memo = self.memo

        standard_entry_class_code: str | Unset = UNSET
        if not isinstance(self.standard_entry_class_code, Unset):
            standard_entry_class_code = self.standard_entry_class_code.value

        statement_descriptor = self.statement_descriptor

        token = self.token

        transfer_speed: str | Unset = UNSET
        if not isinstance(self.transfer_speed, Unset):
            transfer_speed = self.transfer_speed.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "funding_source_token": funding_source_token,
                "type": type_,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if memo is not UNSET:
            field_dict["memo"] = memo
        if standard_entry_class_code is not UNSET:
            field_dict["standard_entry_class_code"] = standard_entry_class_code
        if statement_descriptor is not UNSET:
            field_dict["statement_descriptor"] = statement_descriptor
        if token is not UNSET:
            field_dict["token"] = token
        if transfer_speed is not UNSET:
            field_dict["transfer_speed"] = transfer_speed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        funding_source_token = d.pop("funding_source_token")

        type_ = BankTransferRequestModelType(d.pop("type"))

        _channel = d.pop("channel", UNSET)
        channel: BankTransferRequestModelChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = BankTransferRequestModelChannel(_channel)

        created_by = d.pop("created_by", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        memo = d.pop("memo", UNSET)

        _standard_entry_class_code = d.pop("standard_entry_class_code", UNSET)
        standard_entry_class_code: BankTransferRequestModelStandardEntryClassCode | Unset
        if isinstance(_standard_entry_class_code, Unset):
            standard_entry_class_code = UNSET
        else:
            standard_entry_class_code = BankTransferRequestModelStandardEntryClassCode(_standard_entry_class_code)

        statement_descriptor = d.pop("statement_descriptor", UNSET)

        token = d.pop("token", UNSET)

        _transfer_speed = d.pop("transfer_speed", UNSET)
        transfer_speed: BankTransferRequestModelTransferSpeed | Unset
        if isinstance(_transfer_speed, Unset):
            transfer_speed = UNSET
        else:
            transfer_speed = BankTransferRequestModelTransferSpeed(_transfer_speed)

        bank_transfer_request_model = cls(
            amount=amount,
            funding_source_token=funding_source_token,
            type_=type_,
            channel=channel,
            created_by=created_by,
            currency_code=currency_code,
            memo=memo,
            standard_entry_class_code=standard_entry_class_code,
            statement_descriptor=statement_descriptor,
            token=token,
            transfer_speed=transfer_speed,
        )

        bank_transfer_request_model.additional_properties = d
        return bank_transfer_request_model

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
