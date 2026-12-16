from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.auto_reload_association import AutoReloadAssociation
    from ..models.gpa_order_scope import GpaOrderScope


T = TypeVar("T", bound="AutoReloadModel")


@_attrs_define
class AutoReloadModel:
    """Contains information about an auto reload.
    See <</core-api/auto-reload, Auto Reloads>> for more information.

    Returned if an auto reload was executed.

        Attributes:
            currency_code (str): Three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217 currency code,
                window="_blank"].
            order_scope (GpaOrderScope): Defines the balance threshold and reload amounts.
            active (bool | Unset): Specifies whether the auto reload is active.

                Only one auto reload per level, per object, can be active. Default: True.
            association (AutoReloadAssociation | Unset): Specifies the scope of the auto reload.

                Input no more than one field.
                If no value is supplied, the auto reload applies at the program level.
            funding_source_address_token (str | Unset): Unique identifier of the funding source address to use for this auto
                reload.

                If your funding source is an ACH account, then a `funding_source_address_token` is not required.
                If your funding source is a payment card, you must have at least one funding source address in order to create a
                GPA order.

                Send a `GET` request to `/fundingsources/addresses/user/{user_token}` to retrieve address tokens for a user.

                Send a `GET` request to `/fundingsources/addresses/business/{business_token}` to retrieve address tokens for a
                business.
            funding_source_token (str | Unset): Unique identifier of the funding source to use for this auto reload.

                Send a `GET` request to `/fundingsources/user/{user_token}` to retrieve funding source tokens for a user.

                Send a `GET` request to `/fundingsources/business/{business_token}` to retrieve funding source tokens for a
                business.
            token (str | Unset): Unique identifier of the auto reload.

                If you do not include a token, the system will generate one automatically.
                This token is necessary for use in other API calls, so we recommend that rather than let the system generate
                one, you use a simple string that is easy to remember.
                This value cannot be updated.
    """

    currency_code: str
    order_scope: GpaOrderScope
    active: bool | Unset = True
    association: AutoReloadAssociation | Unset = UNSET
    funding_source_address_token: str | Unset = UNSET
    funding_source_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency_code = self.currency_code

        order_scope = self.order_scope.to_dict()

        active = self.active

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        funding_source_address_token = self.funding_source_address_token

        funding_source_token = self.funding_source_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency_code": currency_code,
                "order_scope": order_scope,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if association is not UNSET:
            field_dict["association"] = association
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if funding_source_token is not UNSET:
            field_dict["funding_source_token"] = funding_source_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auto_reload_association import AutoReloadAssociation
        from ..models.gpa_order_scope import GpaOrderScope

        d = dict(src_dict)
        currency_code = d.pop("currency_code")

        order_scope = GpaOrderScope.from_dict(d.pop("order_scope"))

        active = d.pop("active", UNSET)

        _association = d.pop("association", UNSET)
        association: AutoReloadAssociation | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = AutoReloadAssociation.from_dict(_association)

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        funding_source_token = d.pop("funding_source_token", UNSET)

        token = d.pop("token", UNSET)

        auto_reload_model = cls(
            currency_code=currency_code,
            order_scope=order_scope,
            active=active,
            association=association,
            funding_source_address_token=funding_source_address_token,
            funding_source_token=funding_source_token,
            token=token,
        )

        auto_reload_model.additional_properties = d
        return auto_reload_model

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
