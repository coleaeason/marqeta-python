from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.chargeback_request_channel import ChargebackRequestChannel
from ..models.chargeback_request_reason_description import ChargebackRequestReasonDescription
from ..models.chargeback_request_status import ChargebackRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChargebackRequest")


@_attrs_define
class ChargebackRequest:
    """
    Attributes:
        amount (float):
        channel (ChargebackRequestChannel):
        transaction_token (str):
        credit_user (bool | Unset):  Default: True.
        currency_code (str | Unset):
        memo (str | Unset):
        pre_initiated (bool | Unset):
        reason_code (str | Unset): Either 'reason_code' or 'reason_description' is required
        reason_description (ChargebackRequestReasonDescription | Unset): Either 'reason_description' or 'reason_code' is
            required
        regulation_type (str | Unset):
        status (ChargebackRequestStatus | Unset):
        token (str | Unset):
    """

    amount: float
    channel: ChargebackRequestChannel
    transaction_token: str
    credit_user: bool | Unset = True
    currency_code: str | Unset = UNSET
    memo: str | Unset = UNSET
    pre_initiated: bool | Unset = UNSET
    reason_code: str | Unset = UNSET
    reason_description: ChargebackRequestReasonDescription | Unset = UNSET
    regulation_type: str | Unset = UNSET
    status: ChargebackRequestStatus | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        channel = self.channel.value

        transaction_token = self.transaction_token

        credit_user = self.credit_user

        currency_code = self.currency_code

        memo = self.memo

        pre_initiated = self.pre_initiated

        reason_code = self.reason_code

        reason_description: str | Unset = UNSET
        if not isinstance(self.reason_description, Unset):
            reason_description = self.reason_description.value

        regulation_type = self.regulation_type

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "channel": channel,
                "transaction_token": transaction_token,
            }
        )
        if credit_user is not UNSET:
            field_dict["credit_user"] = credit_user
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if memo is not UNSET:
            field_dict["memo"] = memo
        if pre_initiated is not UNSET:
            field_dict["pre_initiated"] = pre_initiated
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if reason_description is not UNSET:
            field_dict["reason_description"] = reason_description
        if regulation_type is not UNSET:
            field_dict["regulation_type"] = regulation_type
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        channel = ChargebackRequestChannel(d.pop("channel"))

        transaction_token = d.pop("transaction_token")

        credit_user = d.pop("credit_user", UNSET)

        currency_code = d.pop("currency_code", UNSET)

        memo = d.pop("memo", UNSET)

        pre_initiated = d.pop("pre_initiated", UNSET)

        reason_code = d.pop("reason_code", UNSET)

        _reason_description = d.pop("reason_description", UNSET)
        reason_description: ChargebackRequestReasonDescription | Unset
        if isinstance(_reason_description, Unset):
            reason_description = UNSET
        else:
            reason_description = ChargebackRequestReasonDescription(_reason_description)

        regulation_type = d.pop("regulation_type", UNSET)

        _status = d.pop("status", UNSET)
        status: ChargebackRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ChargebackRequestStatus(_status)

        token = d.pop("token", UNSET)

        chargeback_request = cls(
            amount=amount,
            channel=channel,
            transaction_token=transaction_token,
            credit_user=credit_user,
            currency_code=currency_code,
            memo=memo,
            pre_initiated=pre_initiated,
            reason_code=reason_code,
            reason_description=reason_description,
            regulation_type=regulation_type,
            status=status,
            token=token,
        )

        chargeback_request.additional_properties = d
        return chargeback_request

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
