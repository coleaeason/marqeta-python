from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_detail import FeeDetail


T = TypeVar("T", bound="FeeTransferResponse")


@_attrs_define
class FeeTransferResponse:
    """Contains information about a fee charge, including the amount, currency code, and user or business token.

    Attributes:
        business_token (str): Specifies the business account holder to which the fee applies.
        created_time (datetime.datetime): Date and time when the `fee_charge` object was created, in UTC.
        fees (list[FeeDetail]): Contains attributes that define characteristics of one or more fees.
        token (str): Unique identifier of the fee transfer.
        user_token (str): Specifies the user account holder to which the fee applies.
        tags (str | Unset): Metadata about the fee charge.

            This field is returned if it exists in the resource.
    """

    business_token: str
    created_time: datetime.datetime
    fees: list[FeeDetail]
    token: str
    user_token: str
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        business_token = self.business_token

        created_time = self.created_time.isoformat()

        fees = []
        for fees_item_data in self.fees:
            fees_item = fees_item_data.to_dict()
            fees.append(fees_item)

        token = self.token

        user_token = self.user_token

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "business_token": business_token,
                "created_time": created_time,
                "fees": fees,
                "token": token,
                "user_token": user_token,
            }
        )
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_detail import FeeDetail

        d = dict(src_dict)
        business_token = d.pop("business_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        fees = []
        _fees = d.pop("fees")
        for fees_item_data in _fees:
            fees_item = FeeDetail.from_dict(fees_item_data)

            fees.append(fees_item)

        token = d.pop("token")

        user_token = d.pop("user_token")

        tags = d.pop("tags", UNSET)

        fee_transfer_response = cls(
            business_token=business_token,
            created_time=created_time,
            fees=fees,
            token=token,
            user_token=user_token,
            tags=tags,
        )

        fee_transfer_response.additional_properties = d
        return fee_transfer_response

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
