from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_config_response_card_level import AccountConfigResponseCardLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_config_min_payment import AccountConfigMinPayment
    from ..models.account_config_payment_holds import AccountConfigPaymentHolds
    from ..models.account_reward import AccountReward
    from ..models.config_fee_schedule_response import ConfigFeeScheduleResponse


T = TypeVar("T", bound="AccountConfigResponse")


@_attrs_define
class AccountConfigResponse:
    """Contains information returned when configuring an account's billing cycle day, payment due day, fees, and more.

    Attributes:
        billing_cycle_day (int): Day of the month when the billing cycle starts.
            If an override value is not provided, the default value is derived from the bundle.
        card_level (AccountConfigResponseCardLevel): Level of the credit card. Default:
            AccountConfigResponseCardLevel.NA.
        e_disclosure_active (bool): A value of `true` indicates that the account holder consents to receiving
            disclosures and statements electronically. Default: False.
        payment_holds (AccountConfigPaymentHolds): Contains configurations for a payment hold.
        fees (list[ConfigFeeScheduleResponse] | Unset): Contains one or more fees associated with the credit account.
        min_payment (AccountConfigMinPayment | Unset): Contains configurations for a minimum payment override on a
            credit account, which overrides the minimum payment configurations on the associated credit product.
        payment_due_day (int | Unset): Day of the month when the payment for the previous billing cycle is due.
        payment_due_interval (int | Unset): Specifies the payment due interval that is used to determine the payment due
            date for a billing cycle.
            A value of -1 indicates one day prior to the next billing cycle date. Default: -1.
        rewards (list[AccountReward] | Unset): Contains one or more rewards associated with the credit account.
    """

    billing_cycle_day: int
    payment_holds: AccountConfigPaymentHolds
    card_level: AccountConfigResponseCardLevel = AccountConfigResponseCardLevel.NA
    e_disclosure_active: bool = False
    fees: list[ConfigFeeScheduleResponse] | Unset = UNSET
    min_payment: AccountConfigMinPayment | Unset = UNSET
    payment_due_day: int | Unset = UNSET
    payment_due_interval: int | Unset = -1
    rewards: list[AccountReward] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_cycle_day = self.billing_cycle_day

        card_level = self.card_level.value

        e_disclosure_active = self.e_disclosure_active

        payment_holds = self.payment_holds.to_dict()

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        min_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_payment, Unset):
            min_payment = self.min_payment.to_dict()

        payment_due_day = self.payment_due_day

        payment_due_interval = self.payment_due_interval

        rewards: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rewards, Unset):
            rewards = []
            for rewards_item_data in self.rewards:
                rewards_item = rewards_item_data.to_dict()
                rewards.append(rewards_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "billing_cycle_day": billing_cycle_day,
                "card_level": card_level,
                "e_disclosure_active": e_disclosure_active,
                "payment_holds": payment_holds,
            }
        )
        if fees is not UNSET:
            field_dict["fees"] = fees
        if min_payment is not UNSET:
            field_dict["min_payment"] = min_payment
        if payment_due_day is not UNSET:
            field_dict["payment_due_day"] = payment_due_day
        if payment_due_interval is not UNSET:
            field_dict["payment_due_interval"] = payment_due_interval
        if rewards is not UNSET:
            field_dict["rewards"] = rewards

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_config_min_payment import AccountConfigMinPayment
        from ..models.account_config_payment_holds import AccountConfigPaymentHolds
        from ..models.account_reward import AccountReward
        from ..models.config_fee_schedule_response import ConfigFeeScheduleResponse

        d = dict(src_dict)
        billing_cycle_day = d.pop("billing_cycle_day")

        card_level = AccountConfigResponseCardLevel(d.pop("card_level"))

        e_disclosure_active = d.pop("e_disclosure_active")

        payment_holds = AccountConfigPaymentHolds.from_dict(d.pop("payment_holds"))

        _fees = d.pop("fees", UNSET)
        fees: list[ConfigFeeScheduleResponse] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = ConfigFeeScheduleResponse.from_dict(fees_item_data)

                fees.append(fees_item)

        _min_payment = d.pop("min_payment", UNSET)
        min_payment: AccountConfigMinPayment | Unset
        if isinstance(_min_payment, Unset):
            min_payment = UNSET
        else:
            min_payment = AccountConfigMinPayment.from_dict(_min_payment)

        payment_due_day = d.pop("payment_due_day", UNSET)

        payment_due_interval = d.pop("payment_due_interval", UNSET)

        _rewards = d.pop("rewards", UNSET)
        rewards: list[AccountReward] | Unset = UNSET
        if _rewards is not UNSET:
            rewards = []
            for rewards_item_data in _rewards:
                rewards_item = AccountReward.from_dict(rewards_item_data)

                rewards.append(rewards_item)

        account_config_response = cls(
            billing_cycle_day=billing_cycle_day,
            card_level=card_level,
            e_disclosure_active=e_disclosure_active,
            payment_holds=payment_holds,
            fees=fees,
            min_payment=min_payment,
            payment_due_day=payment_due_day,
            payment_due_interval=payment_due_interval,
            rewards=rewards,
        )

        account_config_response.additional_properties = d
        return account_config_response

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
