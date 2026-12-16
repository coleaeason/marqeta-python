from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.fee_request_category import FeeRequestCategory
from ..models.fee_request_type import FeeRequestType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_attributes import FeeAttributes


T = TypeVar("T", bound="FeeRequest")


@_attrs_define
class FeeRequest:
    """
    Attributes:
        amount (float):
        currency_code (str):
        name (str):
        active (bool | Unset):  Default: True.
        category (FeeRequestCategory | Unset):
        fee_attributes (FeeAttributes | Unset):
        memo (str | Unset):
        tags (str | Unset):
        token (str | Unset):
        type_ (FeeRequestType | Unset):
    """

    amount: float
    currency_code: str
    name: str
    active: bool | Unset = True
    category: FeeRequestCategory | Unset = UNSET
    fee_attributes: FeeAttributes | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    type_: FeeRequestType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        name = self.name

        active = self.active

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        fee_attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee_attributes, Unset):
            fee_attributes = self.fee_attributes.to_dict()

        memo = self.memo

        tags = self.tags

        token = self.token

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "name": name,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if category is not UNSET:
            field_dict["category"] = category
        if fee_attributes is not UNSET:
            field_dict["fee_attributes"] = fee_attributes
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_attributes import FeeAttributes

        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = d.pop("currency_code")

        name = d.pop("name")

        active = d.pop("active", UNSET)

        _category = d.pop("category", UNSET)
        category: FeeRequestCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = FeeRequestCategory(_category)

        _fee_attributes = d.pop("fee_attributes", UNSET)
        fee_attributes: FeeAttributes | Unset
        if isinstance(_fee_attributes, Unset):
            fee_attributes = UNSET
        else:
            fee_attributes = FeeAttributes.from_dict(_fee_attributes)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: FeeRequestType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = FeeRequestType(_type_)

        fee_request = cls(
            amount=amount,
            currency_code=currency_code,
            name=name,
            active=active,
            category=category,
            fee_attributes=fee_attributes,
            memo=memo,
            tags=tags,
            token=token,
            type_=type_,
        )

        fee_request.additional_properties = d
        return fee_request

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
