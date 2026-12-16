from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_attributes import FeeAttributes


T = TypeVar("T", bound="FeeResponse")


@_attrs_define
class FeeResponse:
    """
    Attributes:
        active (bool):
        amount (float):
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        currency_code (str):
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        name (str): 50 char max
        token (str): 36 char max
        category (str | Unset):
        fee_attributes (FeeAttributes | Unset):
        memo (str | Unset): 255 char max
        tags (str | Unset): 255 char max
        type_ (str | Unset):
    """

    active: bool
    amount: float
    created_time: datetime.datetime
    currency_code: str
    last_modified_time: datetime.datetime
    name: str
    token: str
    category: str | Unset = UNSET
    fee_attributes: FeeAttributes | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        last_modified_time = self.last_modified_time.isoformat()

        name = self.name

        token = self.token

        category = self.category

        fee_attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee_attributes, Unset):
            fee_attributes = self.fee_attributes.to_dict()

        memo = self.memo

        tags = self.tags

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "last_modified_time": last_modified_time,
                "name": name,
                "token": token,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category
        if fee_attributes is not UNSET:
            field_dict["fee_attributes"] = fee_attributes
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_attributes import FeeAttributes

        d = dict(src_dict)
        active = d.pop("active")

        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = d.pop("currency_code")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        name = d.pop("name")

        token = d.pop("token")

        category = d.pop("category", UNSET)

        _fee_attributes = d.pop("fee_attributes", UNSET)
        fee_attributes: FeeAttributes | Unset
        if isinstance(_fee_attributes, Unset):
            fee_attributes = UNSET
        else:
            fee_attributes = FeeAttributes.from_dict(_fee_attributes)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        type_ = d.pop("type", UNSET)

        fee_response = cls(
            active=active,
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            last_modified_time=last_modified_time,
            name=name,
            token=token,
            category=category,
            fee_attributes=fee_attributes,
            memo=memo,
            tags=tags,
            type_=type_,
        )

        fee_response.additional_properties = d
        return fee_response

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
