from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_model import FeeModel


T = TypeVar("T", bound="RealtimeFeeTransferRequest")


@_attrs_define
class RealtimeFeeTransferRequest:
    """
    Attributes:
        fee (FeeModel | Unset): Contains attributes that define characteristics of one or more fees.
            This array is returned in the response when it is included in the request.
        original_transaction_token (str | Unset):
        token (str | Unset):
    """

    fee: FeeModel | Unset = UNSET
    original_transaction_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee, Unset):
            fee = self.fee.to_dict()

        original_transaction_token = self.original_transaction_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fee is not UNSET:
            field_dict["fee"] = fee
        if original_transaction_token is not UNSET:
            field_dict["original_transaction_token"] = original_transaction_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_model import FeeModel

        d = dict(src_dict)
        _fee = d.pop("fee", UNSET)
        fee: FeeModel | Unset
        if isinstance(_fee, Unset):
            fee = UNSET
        else:
            fee = FeeModel.from_dict(_fee)

        original_transaction_token = d.pop("original_transaction_token", UNSET)

        token = d.pop("token", UNSET)

        realtime_fee_transfer_request = cls(
            fee=fee,
            original_transaction_token=original_transaction_token,
            token=token,
        )

        realtime_fee_transfer_request.additional_properties = d
        return realtime_fee_transfer_request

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
