from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_group_merchant_scope_scope import CardGroupMerchantScopeScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="CardGroupMerchantScope")


@_attrs_define
class CardGroupMerchantScope:
    """Defines the group of merchants to which the velocity control applies.

    If no fields are populated, the velocity control applies to all merchants.

        Attributes:
            attribute (str | Unset): Attribute value corresponding to the chosen scope.
                If 'mcc' is chosen, provide the Merchant Category Code (MCC).
                If 'mcc_group' is chosen, provide the token identifying a group of MCCs.
            decline_other_merchants (bool | Unset): Indicates whether to decline transactions at merchants not included in
                the scope.
                If `true`, transactions at merchants not included in the scope will be declined.
                If `false`, transactions at merchants not included in the scope will not be declined.
                *Default value:* `false` Default: False.
            scope (CardGroupMerchantScopeScope | Unset): Scope of the merchant category.
                Can be either 'mcc' or 'mcc_group'.
    """

    attribute: str | Unset = UNSET
    decline_other_merchants: bool | Unset = False
    scope: CardGroupMerchantScopeScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribute = self.attribute

        decline_other_merchants = self.decline_other_merchants

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attribute is not UNSET:
            field_dict["attribute"] = attribute
        if decline_other_merchants is not UNSET:
            field_dict["decline_other_merchants"] = decline_other_merchants
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attribute = d.pop("attribute", UNSET)

        decline_other_merchants = d.pop("decline_other_merchants", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: CardGroupMerchantScopeScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = CardGroupMerchantScopeScope(_scope)

        card_group_merchant_scope = cls(
            attribute=attribute,
            decline_other_merchants=decline_other_merchants,
            scope=scope,
        )

        card_group_merchant_scope.additional_properties = d
        return card_group_merchant_scope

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
