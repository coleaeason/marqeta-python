from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balance_type import BalanceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.apr_schedule_update_req import AprScheduleUpdateReq


T = TypeVar("T", bound="AccountUsageUpdateReq")


@_attrs_define
class AccountUsageUpdateReq:
    """Contains information on how a credit account is used and what types of balances are permitted on the account.

    Attributes:
        type_ (BalanceType): Type of balance.

            * `PURCHASE` - The balance on purchases.
        aprs (list[AprScheduleUpdateReq] | Unset): Contains one or more annual percentage rates (APRs) associated with
            the credit account.
    """

    type_: BalanceType
    aprs: list[AprScheduleUpdateReq] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        aprs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.aprs, Unset):
            aprs = []
            for aprs_item_data in self.aprs:
                aprs_item = aprs_item_data.to_dict()
                aprs.append(aprs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if aprs is not UNSET:
            field_dict["aprs"] = aprs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.apr_schedule_update_req import AprScheduleUpdateReq

        d = dict(src_dict)
        type_ = BalanceType(d.pop("type"))

        _aprs = d.pop("aprs", UNSET)
        aprs: list[AprScheduleUpdateReq] | Unset = UNSET
        if _aprs is not UNSET:
            aprs = []
            for aprs_item_data in _aprs:
                aprs_item = AprScheduleUpdateReq.from_dict(aprs_item_data)

                aprs.append(aprs_item)

        account_usage_update_req = cls(
            type_=type_,
            aprs=aprs,
        )

        account_usage_update_req.additional_properties = d
        return account_usage_update_req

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
