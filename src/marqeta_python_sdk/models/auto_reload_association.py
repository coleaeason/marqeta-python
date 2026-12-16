from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutoReloadAssociation")


@_attrs_define
class AutoReloadAssociation:
    """Specifies the scope of the auto reload.

    Input no more than one field.
    If no value is supplied, the auto reload applies at the program level.

        Attributes:
            account_template_token (str | Unset):
            business_token (str | Unset): Unique identifier of the business for which the auto reload is configured.

                Send a `GET` request to `/businesses` to retrieve business tokens.
            card_product_token (str | Unset): Unique identifier of the card product for which the auto reload is configured.

                Send a `GET` request to `/cardproducts` to retrieve card product tokens.
            user_token (str | Unset): Unique identifier of the user for which the auto reload is configured.

                Send a `GET` request to `/users` to retrieve user tokens.
    """

    account_template_token: str | Unset = UNSET
    business_token: str | Unset = UNSET
    card_product_token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_template_token = self.account_template_token

        business_token = self.business_token

        card_product_token = self.card_product_token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_template_token is not UNSET:
            field_dict["account_template_token"] = account_template_token
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if card_product_token is not UNSET:
            field_dict["card_product_token"] = card_product_token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_template_token = d.pop("account_template_token", UNSET)

        business_token = d.pop("business_token", UNSET)

        card_product_token = d.pop("card_product_token", UNSET)

        user_token = d.pop("user_token", UNSET)

        auto_reload_association = cls(
            account_template_token=account_template_token,
            business_token=business_token,
            card_product_token=card_product_token,
            user_token=user_token,
        )

        auto_reload_association.additional_properties = d
        return auto_reload_association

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
