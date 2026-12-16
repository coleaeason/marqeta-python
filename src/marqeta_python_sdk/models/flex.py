from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.flex_action import FlexAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="Flex")


@_attrs_define
class Flex:
    """Contains information about a Flexible Credential transaction.

    Attributes:
        action (FlexAction | Unset): Indicates whether the Flexible Credential transaction object is actionable
            (`inquiry`) or merely informative (`advice`).
        eligible (str | Unset): Indicates whether or not the transaction is eligible for Flexible Credential
            transactions.
        eligible_products (list[str] | Unset): Specifies which of the payment instrument's credentials is eligible for
            this transaction:

            * A value of `DEBIT` indicates the primary credential.
            * A value of `LOAN` indicates the secondary credential.
        secondary_credential_identifier (str | Unset): Identifies the secondary credential used in the transaction, if
            applicable.
        selected_product (str | Unset): Indicates the eligible product that was used in the transaction.
    """

    action: FlexAction | Unset = UNSET
    eligible: str | Unset = UNSET
    eligible_products: list[str] | Unset = UNSET
    secondary_credential_identifier: str | Unset = UNSET
    selected_product: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        eligible = self.eligible

        eligible_products: list[str] | Unset = UNSET
        if not isinstance(self.eligible_products, Unset):
            eligible_products = self.eligible_products

        secondary_credential_identifier = self.secondary_credential_identifier

        selected_product = self.selected_product

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if eligible is not UNSET:
            field_dict["eligible"] = eligible
        if eligible_products is not UNSET:
            field_dict["eligible_products"] = eligible_products
        if secondary_credential_identifier is not UNSET:
            field_dict["secondary_credential_identifier"] = secondary_credential_identifier
        if selected_product is not UNSET:
            field_dict["selected_product"] = selected_product

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: FlexAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = FlexAction(_action)

        eligible = d.pop("eligible", UNSET)

        eligible_products = cast(list[str], d.pop("eligible_products", UNSET))

        secondary_credential_identifier = d.pop("secondary_credential_identifier", UNSET)

        selected_product = d.pop("selected_product", UNSET)

        flex = cls(
            action=action,
            eligible=eligible,
            eligible_products=eligible_products,
            secondary_credential_identifier=secondary_credential_identifier,
            selected_product=selected_product,
        )

        flex.additional_properties = d
        return flex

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
