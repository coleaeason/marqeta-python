from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balance_type import BalanceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_fee import AccountFee
    from ..models.apr_schedule_response import AprScheduleResponse


T = TypeVar("T", bound="AccountUsageResponse")


@_attrs_define
class AccountUsageResponse:
    """Contains information on how a credit account is used and what types of balances are permitted on the account.

    Attributes:
        aprs (list[AprScheduleResponse]): Contains one or more APRs associated with the type of balance on the credit
            account.
        type_ (BalanceType): Type of balance.

            * `PURCHASE` - The balance on purchases.
        fees (list[AccountFee] | Unset): Contains one or more fees associated with the usage type.
    """

    aprs: list[AprScheduleResponse]
    type_: BalanceType
    fees: list[AccountFee] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aprs = []
        for aprs_item_data in self.aprs:
            aprs_item = aprs_item_data.to_dict()
            aprs.append(aprs_item)

        type_ = self.type_.value

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aprs": aprs,
                "type": type_,
            }
        )
        if fees is not UNSET:
            field_dict["fees"] = fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_fee import AccountFee
        from ..models.apr_schedule_response import AprScheduleResponse

        d = dict(src_dict)
        aprs = []
        _aprs = d.pop("aprs")
        for aprs_item_data in _aprs:
            aprs_item = AprScheduleResponse.from_dict(aprs_item_data)

            aprs.append(aprs_item)

        type_ = BalanceType(d.pop("type"))

        _fees = d.pop("fees", UNSET)
        fees: list[AccountFee] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = AccountFee.from_dict(fees_item_data)

                fees.append(fees_item)

        account_usage_response = cls(
            aprs=aprs,
            type_=type_,
            fees=fees,
        )

        account_usage_response.additional_properties = d
        return account_usage_response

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
