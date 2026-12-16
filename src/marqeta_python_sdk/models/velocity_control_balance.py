from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.velocity_window import VelocityWindow
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.association import Association
    from ..models.card_group_merchant_scope import CardGroupMerchantScope
    from ..models.velocity_control_balance_available import VelocityControlBalanceAvailable


T = TypeVar("T", bound="VelocityControlBalance")


@_attrs_define
class VelocityControlBalance:
    """
    Attributes:
        amount_limit (float): Maximum monetary sum that can be cleared within the time period defined by velocity
            period.
        currency_code (str): Three-character ISO 4217 currency code.
        active (bool | Unset): Indicates whether the velocity control is active. Default: False.
        association (Association | Unset): Defines to which the velocity control applies.
        merchant_scope (CardGroupMerchantScope | Unset): Defines the group of merchants to which the velocity control
            applies.

            If no fields are populated, the velocity control applies to all merchants.
        name (str | Unset): Description of how the velocity control restricts spending.
            For example, "Max spend of $500 per day" or "Max spend of $5000 per month for non-exempt employees".
        token (str | Unset): Unique identifier of the velocity control.
        usage_limit (int | Unset): Maximum number of times a card can be used within the time period defined by the
            `velocity_window` field.

            Leave `null` to indicate that the card can be used an unlimited number of times.
        velocity_window (VelocityWindow | Unset): Defines the time period to which the `amount_limit` and `usage_limit`
            fields apply:
            * *MONTH* – one month; months begin on the first day of month at 00:00:00 ET.
        velocity_window_start_day (int | Unset): Start day of the velocity window defined by the `velocity_window`
            field.
            Default value is `1`
        available (VelocityControlBalanceAvailable | Unset):
    """

    amount_limit: float
    currency_code: str
    active: bool | Unset = False
    association: Association | Unset = UNSET
    merchant_scope: CardGroupMerchantScope | Unset = UNSET
    name: str | Unset = UNSET
    token: str | Unset = UNSET
    usage_limit: int | Unset = UNSET
    velocity_window: VelocityWindow | Unset = UNSET
    velocity_window_start_day: int | Unset = UNSET
    available: VelocityControlBalanceAvailable | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount_limit = self.amount_limit

        currency_code = self.currency_code

        active = self.active

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        merchant_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant_scope, Unset):
            merchant_scope = self.merchant_scope.to_dict()

        name = self.name

        token = self.token

        usage_limit = self.usage_limit

        velocity_window: str | Unset = UNSET
        if not isinstance(self.velocity_window, Unset):
            velocity_window = self.velocity_window.value

        velocity_window_start_day = self.velocity_window_start_day

        available: dict[str, Any] | Unset = UNSET
        if not isinstance(self.available, Unset):
            available = self.available.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount_limit": amount_limit,
                "currency_code": currency_code,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if association is not UNSET:
            field_dict["association"] = association
        if merchant_scope is not UNSET:
            field_dict["merchant_scope"] = merchant_scope
        if name is not UNSET:
            field_dict["name"] = name
        if token is not UNSET:
            field_dict["token"] = token
        if usage_limit is not UNSET:
            field_dict["usage_limit"] = usage_limit
        if velocity_window is not UNSET:
            field_dict["velocity_window"] = velocity_window
        if velocity_window_start_day is not UNSET:
            field_dict["velocity_window_start_day"] = velocity_window_start_day
        if available is not UNSET:
            field_dict["available"] = available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.association import Association
        from ..models.card_group_merchant_scope import CardGroupMerchantScope
        from ..models.velocity_control_balance_available import VelocityControlBalanceAvailable

        d = dict(src_dict)
        amount_limit = d.pop("amount_limit")

        currency_code = d.pop("currency_code")

        active = d.pop("active", UNSET)

        _association = d.pop("association", UNSET)
        association: Association | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = Association.from_dict(_association)

        _merchant_scope = d.pop("merchant_scope", UNSET)
        merchant_scope: CardGroupMerchantScope | Unset
        if isinstance(_merchant_scope, Unset):
            merchant_scope = UNSET
        else:
            merchant_scope = CardGroupMerchantScope.from_dict(_merchant_scope)

        name = d.pop("name", UNSET)

        token = d.pop("token", UNSET)

        usage_limit = d.pop("usage_limit", UNSET)

        _velocity_window = d.pop("velocity_window", UNSET)
        velocity_window: VelocityWindow | Unset
        if isinstance(_velocity_window, Unset):
            velocity_window = UNSET
        else:
            velocity_window = VelocityWindow(_velocity_window)

        velocity_window_start_day = d.pop("velocity_window_start_day", UNSET)

        _available = d.pop("available", UNSET)
        available: VelocityControlBalanceAvailable | Unset
        if isinstance(_available, Unset):
            available = UNSET
        else:
            available = VelocityControlBalanceAvailable.from_dict(_available)

        velocity_control_balance = cls(
            amount_limit=amount_limit,
            currency_code=currency_code,
            active=active,
            association=association,
            merchant_scope=merchant_scope,
            name=name,
            token=token,
            usage_limit=usage_limit,
            velocity_window=velocity_window,
            velocity_window_start_day=velocity_window_start_day,
            available=available,
        )

        velocity_control_balance.additional_properties = d
        return velocity_control_balance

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
