from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_address import BillingAddress


T = TypeVar("T", bound="CardOptions")


@_attrs_define
class CardOptions:
    """
    Attributes:
        billing_address (BillingAddress | Unset):
        card_present (bool | Unset):  Default: False.
        cvv (str | Unset):
        expiration (str | Unset):
    """

    billing_address: BillingAddress | Unset = UNSET
    card_present: bool | Unset = False
    cvv: str | Unset = UNSET
    expiration: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_address, Unset):
            billing_address = self.billing_address.to_dict()

        card_present = self.card_present

        cvv = self.cvv

        expiration = self.expiration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_address is not UNSET:
            field_dict["billing_address"] = billing_address
        if card_present is not UNSET:
            field_dict["card_present"] = card_present
        if cvv is not UNSET:
            field_dict["cvv"] = cvv
        if expiration is not UNSET:
            field_dict["expiration"] = expiration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_address import BillingAddress

        d = dict(src_dict)
        _billing_address = d.pop("billing_address", UNSET)
        billing_address: BillingAddress | Unset
        if isinstance(_billing_address, Unset):
            billing_address = UNSET
        else:
            billing_address = BillingAddress.from_dict(_billing_address)

        card_present = d.pop("card_present", UNSET)

        cvv = d.pop("cvv", UNSET)

        expiration = d.pop("expiration", UNSET)

        card_options = cls(
            billing_address=billing_address,
            card_present=card_present,
            cvv=cvv,
            expiration=expiration,
        )

        card_options.additional_properties = d
        return card_options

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
