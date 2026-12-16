from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.auto_reload_association import AutoReloadAssociation
    from ..models.order_scope import OrderScope


T = TypeVar("T", bound="AutoReloadUpdateModel")


@_attrs_define
class AutoReloadUpdateModel:
    """
    Attributes:
        active (bool | Unset):  Default: True.
        association (AutoReloadAssociation | Unset): Specifies the scope of the auto reload.

            Input no more than one field.
            If no value is supplied, the auto reload applies at the program level.
        currency_code (str | Unset):
        funding_source_address_token (str | Unset):
        funding_source_token (str | Unset):
        order_scope (OrderScope | Unset): Defines the scope of the AutoReload, either GPA or MSA
        token (str | Unset):
    """

    active: bool | Unset = True
    association: AutoReloadAssociation | Unset = UNSET
    currency_code: str | Unset = UNSET
    funding_source_address_token: str | Unset = UNSET
    funding_source_token: str | Unset = UNSET
    order_scope: OrderScope | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        currency_code = self.currency_code

        funding_source_address_token = self.funding_source_address_token

        funding_source_token = self.funding_source_token

        order_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_scope, Unset):
            order_scope = self.order_scope.to_dict()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if association is not UNSET:
            field_dict["association"] = association
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if funding_source_token is not UNSET:
            field_dict["funding_source_token"] = funding_source_token
        if order_scope is not UNSET:
            field_dict["order_scope"] = order_scope
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auto_reload_association import AutoReloadAssociation
        from ..models.order_scope import OrderScope

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        _association = d.pop("association", UNSET)
        association: AutoReloadAssociation | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = AutoReloadAssociation.from_dict(_association)

        currency_code = d.pop("currency_code", UNSET)

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        funding_source_token = d.pop("funding_source_token", UNSET)

        _order_scope = d.pop("order_scope", UNSET)
        order_scope: OrderScope | Unset
        if isinstance(_order_scope, Unset):
            order_scope = UNSET
        else:
            order_scope = OrderScope.from_dict(_order_scope)

        token = d.pop("token", UNSET)

        auto_reload_update_model = cls(
            active=active,
            association=association,
            currency_code=currency_code,
            funding_source_address_token=funding_source_address_token,
            funding_source_token=funding_source_token,
            order_scope=order_scope,
            token=token,
        )

        auto_reload_update_model.additional_properties = d
        return auto_reload_update_model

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
