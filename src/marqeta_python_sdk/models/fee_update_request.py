from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fee_update_request_category import FeeUpdateRequestCategory
from ..models.fee_update_request_type import FeeUpdateRequestType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_attributes import FeeAttributes


T = TypeVar("T", bound="FeeUpdateRequest")


@_attrs_define
class FeeUpdateRequest:
    """
    Attributes:
        active (bool | Unset):  Default: True.
        amount (float | Unset):
        category (FeeUpdateRequestCategory | Unset):
        currency_code (str | Unset):
        fee_attributes (FeeAttributes | Unset):
        memo (str | Unset):
        name (str | Unset):
        tags (str | Unset):
        type_ (FeeUpdateRequestType | Unset):
    """

    active: bool | Unset = True
    amount: float | Unset = UNSET
    category: FeeUpdateRequestCategory | Unset = UNSET
    currency_code: str | Unset = UNSET
    fee_attributes: FeeAttributes | Unset = UNSET
    memo: str | Unset = UNSET
    name: str | Unset = UNSET
    tags: str | Unset = UNSET
    type_: FeeUpdateRequestType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        amount = self.amount

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        currency_code = self.currency_code

        fee_attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee_attributes, Unset):
            fee_attributes = self.fee_attributes.to_dict()

        memo = self.memo

        name = self.name

        tags = self.tags

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if amount is not UNSET:
            field_dict["amount"] = amount
        if category is not UNSET:
            field_dict["category"] = category
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if fee_attributes is not UNSET:
            field_dict["fee_attributes"] = fee_attributes
        if memo is not UNSET:
            field_dict["memo"] = memo
        if name is not UNSET:
            field_dict["name"] = name
        if tags is not UNSET:
            field_dict["tags"] = tags
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_attributes import FeeAttributes

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        amount = d.pop("amount", UNSET)

        _category = d.pop("category", UNSET)
        category: FeeUpdateRequestCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = FeeUpdateRequestCategory(_category)

        currency_code = d.pop("currency_code", UNSET)

        _fee_attributes = d.pop("fee_attributes", UNSET)
        fee_attributes: FeeAttributes | Unset
        if isinstance(_fee_attributes, Unset):
            fee_attributes = UNSET
        else:
            fee_attributes = FeeAttributes.from_dict(_fee_attributes)

        memo = d.pop("memo", UNSET)

        name = d.pop("name", UNSET)

        tags = d.pop("tags", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: FeeUpdateRequestType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = FeeUpdateRequestType(_type_)

        fee_update_request = cls(
            active=active,
            amount=amount,
            category=category,
            currency_code=currency_code,
            fee_attributes=fee_attributes,
            memo=memo,
            name=name,
            tags=tags,
            type_=type_,
        )

        fee_update_request.additional_properties = d
        return fee_update_request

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
