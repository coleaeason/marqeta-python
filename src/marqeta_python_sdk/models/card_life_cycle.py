from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_life_cycle_reloadability import CardLifeCycleReloadability
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_product_expiration_offset import CardProductExpirationOffset


T = TypeVar("T", bound="CardLifeCycle")


@_attrs_define
class CardLifeCycle:
    """
    Attributes:
        activate_upon_issue (bool | Unset):  Default: False.
        card_service_code (int | Unset):  Default: 101.
        expiration_offset (CardProductExpirationOffset | Unset):
        reloadability (CardLifeCycleReloadability | Unset):
        update_expiration_upon_activation (bool | Unset):  Default: False.
    """

    activate_upon_issue: bool | Unset = False
    card_service_code: int | Unset = 101
    expiration_offset: CardProductExpirationOffset | Unset = UNSET
    reloadability: CardLifeCycleReloadability | Unset = UNSET
    update_expiration_upon_activation: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        activate_upon_issue = self.activate_upon_issue

        card_service_code = self.card_service_code

        expiration_offset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiration_offset, Unset):
            expiration_offset = self.expiration_offset.to_dict()

        reloadability: str | Unset = UNSET
        if not isinstance(self.reloadability, Unset):
            reloadability = self.reloadability.value

        update_expiration_upon_activation = self.update_expiration_upon_activation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if activate_upon_issue is not UNSET:
            field_dict["activate_upon_issue"] = activate_upon_issue
        if card_service_code is not UNSET:
            field_dict["card_service_code"] = card_service_code
        if expiration_offset is not UNSET:
            field_dict["expiration_offset"] = expiration_offset
        if reloadability is not UNSET:
            field_dict["reloadability"] = reloadability
        if update_expiration_upon_activation is not UNSET:
            field_dict["update_expiration_upon_activation"] = update_expiration_upon_activation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_product_expiration_offset import CardProductExpirationOffset

        d = dict(src_dict)
        activate_upon_issue = d.pop("activate_upon_issue", UNSET)

        card_service_code = d.pop("card_service_code", UNSET)

        _expiration_offset = d.pop("expiration_offset", UNSET)
        expiration_offset: CardProductExpirationOffset | Unset
        if isinstance(_expiration_offset, Unset):
            expiration_offset = UNSET
        else:
            expiration_offset = CardProductExpirationOffset.from_dict(_expiration_offset)

        _reloadability = d.pop("reloadability", UNSET)
        reloadability: CardLifeCycleReloadability | Unset
        if isinstance(_reloadability, Unset):
            reloadability = UNSET
        else:
            reloadability = CardLifeCycleReloadability(_reloadability)

        update_expiration_upon_activation = d.pop("update_expiration_upon_activation", UNSET)

        card_life_cycle = cls(
            activate_upon_issue=activate_upon_issue,
            card_service_code=card_service_code,
            expiration_offset=expiration_offset,
            reloadability=reloadability,
            update_expiration_upon_activation=update_expiration_upon_activation,
        )

        card_life_cycle.additional_properties = d
        return card_life_cycle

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
