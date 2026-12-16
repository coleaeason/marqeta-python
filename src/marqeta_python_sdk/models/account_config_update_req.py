from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_config_min_payment import AccountConfigMinPayment
    from ..models.account_config_payment_holds import AccountConfigPaymentHolds
    from ..models.config_fee_schedule_req import ConfigFeeScheduleReq


T = TypeVar("T", bound="AccountConfigUpdateReq")


@_attrs_define
class AccountConfigUpdateReq:
    """Contains information relevant for updating configurations for electronic disclosures, fees, payment holds, and
    minimum payment.

        Attributes:
            e_disclosure_active (bool | Unset): A value of `true` indicates that the account holder consents to receiving
                disclosures and statements electronically. Default: False.
            fees (list[ConfigFeeScheduleReq] | Unset): Contains one or more fees associated with the credit account.
            min_payment (AccountConfigMinPayment | Unset): Contains configurations for a minimum payment override on a
                credit account, which overrides the minimum payment configurations on the associated credit product.
            payment_due_interval (int | Unset): Specifies the payment due interval that is used to determine the payment due
                date for a billing cycle.
                A value of -1 indicates one day prior to the next billing cycle date.

                For consumer programs, a minimum gap of 21 days is required between when a statement is delivered and the
                payment due date.
            payment_holds (AccountConfigPaymentHolds | Unset): Contains configurations for a payment hold.
    """

    e_disclosure_active: bool | Unset = False
    fees: list[ConfigFeeScheduleReq] | Unset = UNSET
    min_payment: AccountConfigMinPayment | Unset = UNSET
    payment_due_interval: int | Unset = UNSET
    payment_holds: AccountConfigPaymentHolds | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        e_disclosure_active = self.e_disclosure_active

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        min_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_payment, Unset):
            min_payment = self.min_payment.to_dict()

        payment_due_interval = self.payment_due_interval

        payment_holds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_holds, Unset):
            payment_holds = self.payment_holds.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if e_disclosure_active is not UNSET:
            field_dict["e_disclosure_active"] = e_disclosure_active
        if fees is not UNSET:
            field_dict["fees"] = fees
        if min_payment is not UNSET:
            field_dict["min_payment"] = min_payment
        if payment_due_interval is not UNSET:
            field_dict["payment_due_interval"] = payment_due_interval
        if payment_holds is not UNSET:
            field_dict["payment_holds"] = payment_holds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_config_min_payment import AccountConfigMinPayment
        from ..models.account_config_payment_holds import AccountConfigPaymentHolds
        from ..models.config_fee_schedule_req import ConfigFeeScheduleReq

        d = dict(src_dict)
        e_disclosure_active = d.pop("e_disclosure_active", UNSET)

        _fees = d.pop("fees", UNSET)
        fees: list[ConfigFeeScheduleReq] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = ConfigFeeScheduleReq.from_dict(fees_item_data)

                fees.append(fees_item)

        _min_payment = d.pop("min_payment", UNSET)
        min_payment: AccountConfigMinPayment | Unset
        if isinstance(_min_payment, Unset):
            min_payment = UNSET
        else:
            min_payment = AccountConfigMinPayment.from_dict(_min_payment)

        payment_due_interval = d.pop("payment_due_interval", UNSET)

        _payment_holds = d.pop("payment_holds", UNSET)
        payment_holds: AccountConfigPaymentHolds | Unset
        if isinstance(_payment_holds, Unset):
            payment_holds = UNSET
        else:
            payment_holds = AccountConfigPaymentHolds.from_dict(_payment_holds)

        account_config_update_req = cls(
            e_disclosure_active=e_disclosure_active,
            fees=fees,
            min_payment=min_payment,
            payment_due_interval=payment_due_interval,
            payment_holds=payment_holds,
        )

        account_config_update_req.additional_properties = d
        return account_config_update_req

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
