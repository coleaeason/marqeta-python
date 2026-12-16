from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bank_transfer_response_model_channel import BankTransferResponseModelChannel
from ..models.bank_transfer_response_model_standard_entry_class_code import (
    BankTransferResponseModelStandardEntryClassCode,
)
from ..models.bank_transfer_response_model_status import BankTransferResponseModelStatus
from ..models.bank_transfer_response_model_transfer_speed import BankTransferResponseModelTransferSpeed
from ..models.bank_transfer_response_model_type import BankTransferResponseModelType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bank_transfer_transition_response_model import BankTransferTransitionResponseModel


T = TypeVar("T", bound="BankTransferResponseModel")


@_attrs_define
class BankTransferResponseModel:
    """
    Attributes:
        amount (float):
        funding_source_token (str):
        type_ (BankTransferResponseModelType):
        batch_number (str | Unset):
        channel (BankTransferResponseModelChannel | Unset): default = API
        created_by (str | Unset):
        created_time (datetime.datetime | Unset):
        currency_code (str | Unset): default = USD
        is_early_funded (bool | Unset):
        last_modified_time (datetime.datetime | Unset):
        memo (str | Unset):
        return_code (str | Unset):
        return_reason (str | Unset):
        standard_entry_class_code (BankTransferResponseModelStandardEntryClassCode | Unset):
        statement_descriptor (str | Unset):
        status (BankTransferResponseModelStatus | Unset):
        token (str | Unset):
        transfer_speed (BankTransferResponseModelTransferSpeed | Unset): default = STANDARD
        transitions (list[BankTransferTransitionResponseModel] | Unset):
    """

    amount: float
    funding_source_token: str
    type_: BankTransferResponseModelType
    batch_number: str | Unset = UNSET
    channel: BankTransferResponseModelChannel | Unset = UNSET
    created_by: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    currency_code: str | Unset = UNSET
    is_early_funded: bool | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    memo: str | Unset = UNSET
    return_code: str | Unset = UNSET
    return_reason: str | Unset = UNSET
    standard_entry_class_code: BankTransferResponseModelStandardEntryClassCode | Unset = UNSET
    statement_descriptor: str | Unset = UNSET
    status: BankTransferResponseModelStatus | Unset = UNSET
    token: str | Unset = UNSET
    transfer_speed: BankTransferResponseModelTransferSpeed | Unset = UNSET
    transitions: list[BankTransferTransitionResponseModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        funding_source_token = self.funding_source_token

        type_ = self.type_.value

        batch_number = self.batch_number

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        created_by = self.created_by

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        is_early_funded = self.is_early_funded

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        memo = self.memo

        return_code = self.return_code

        return_reason = self.return_reason

        standard_entry_class_code: str | Unset = UNSET
        if not isinstance(self.standard_entry_class_code, Unset):
            standard_entry_class_code = self.standard_entry_class_code.value

        statement_descriptor = self.statement_descriptor

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        transfer_speed: str | Unset = UNSET
        if not isinstance(self.transfer_speed, Unset):
            transfer_speed = self.transfer_speed.value

        transitions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.transitions, Unset):
            transitions = []
            for transitions_item_data in self.transitions:
                transitions_item = transitions_item_data.to_dict()
                transitions.append(transitions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "funding_source_token": funding_source_token,
                "type": type_,
            }
        )
        if batch_number is not UNSET:
            field_dict["batch_number"] = batch_number
        if channel is not UNSET:
            field_dict["channel"] = channel
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if is_early_funded is not UNSET:
            field_dict["is_early_funded"] = is_early_funded
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if memo is not UNSET:
            field_dict["memo"] = memo
        if return_code is not UNSET:
            field_dict["return_code"] = return_code
        if return_reason is not UNSET:
            field_dict["return_reason"] = return_reason
        if standard_entry_class_code is not UNSET:
            field_dict["standard_entry_class_code"] = standard_entry_class_code
        if statement_descriptor is not UNSET:
            field_dict["statement_descriptor"] = statement_descriptor
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if transfer_speed is not UNSET:
            field_dict["transfer_speed"] = transfer_speed
        if transitions is not UNSET:
            field_dict["transitions"] = transitions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bank_transfer_transition_response_model import BankTransferTransitionResponseModel

        d = dict(src_dict)
        amount = d.pop("amount")

        funding_source_token = d.pop("funding_source_token")

        type_ = BankTransferResponseModelType(d.pop("type"))

        batch_number = d.pop("batch_number", UNSET)

        _channel = d.pop("channel", UNSET)
        channel: BankTransferResponseModelChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = BankTransferResponseModelChannel(_channel)

        created_by = d.pop("created_by", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        currency_code = d.pop("currency_code", UNSET)

        is_early_funded = d.pop("is_early_funded", UNSET)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        memo = d.pop("memo", UNSET)

        return_code = d.pop("return_code", UNSET)

        return_reason = d.pop("return_reason", UNSET)

        _standard_entry_class_code = d.pop("standard_entry_class_code", UNSET)
        standard_entry_class_code: BankTransferResponseModelStandardEntryClassCode | Unset
        if isinstance(_standard_entry_class_code, Unset):
            standard_entry_class_code = UNSET
        else:
            standard_entry_class_code = BankTransferResponseModelStandardEntryClassCode(_standard_entry_class_code)

        statement_descriptor = d.pop("statement_descriptor", UNSET)

        _status = d.pop("status", UNSET)
        status: BankTransferResponseModelStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BankTransferResponseModelStatus(_status)

        token = d.pop("token", UNSET)

        _transfer_speed = d.pop("transfer_speed", UNSET)
        transfer_speed: BankTransferResponseModelTransferSpeed | Unset
        if isinstance(_transfer_speed, Unset):
            transfer_speed = UNSET
        else:
            transfer_speed = BankTransferResponseModelTransferSpeed(_transfer_speed)

        _transitions = d.pop("transitions", UNSET)
        transitions: list[BankTransferTransitionResponseModel] | Unset = UNSET
        if _transitions is not UNSET:
            transitions = []
            for transitions_item_data in _transitions:
                transitions_item = BankTransferTransitionResponseModel.from_dict(transitions_item_data)

                transitions.append(transitions_item)

        bank_transfer_response_model = cls(
            amount=amount,
            funding_source_token=funding_source_token,
            type_=type_,
            batch_number=batch_number,
            channel=channel,
            created_by=created_by,
            created_time=created_time,
            currency_code=currency_code,
            is_early_funded=is_early_funded,
            last_modified_time=last_modified_time,
            memo=memo,
            return_code=return_code,
            return_reason=return_reason,
            standard_entry_class_code=standard_entry_class_code,
            statement_descriptor=statement_descriptor,
            status=status,
            token=token,
            transfer_speed=transfer_speed,
            transitions=transitions,
        )

        bank_transfer_response_model.additional_properties = d
        return bank_transfer_response_model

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
