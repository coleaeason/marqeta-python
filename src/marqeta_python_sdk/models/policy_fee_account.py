from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_fee_foreign_transaction import PolicyFeeForeignTransaction
    from ..models.policy_fee_payment import PolicyFeePayment
    from ..models.policy_fee_periodic import PolicyFeePeriodic


T = TypeVar("T", bound="PolicyFeeAccount")


@_attrs_define
class PolicyFeeAccount:
    """Contains information on the fees in an account's fee policy.

    Attributes:
        annual_fee (PolicyFeePeriodic | Unset): Contains information on a specific periodic fee in a fee policy.
        foreign_transaction_fee (PolicyFeeForeignTransaction | Unset): Contains information on a specific fee in a fee
            policy.
        late_payment (PolicyFeePayment | Unset): Contains information on a specific fee in a fee policy.
        monthly_fee (PolicyFeePeriodic | Unset): Contains information on a specific periodic fee in a fee policy.
        returned_payment (PolicyFeePayment | Unset): Contains information on a specific fee in a fee policy.
    """

    annual_fee: PolicyFeePeriodic | Unset = UNSET
    foreign_transaction_fee: PolicyFeeForeignTransaction | Unset = UNSET
    late_payment: PolicyFeePayment | Unset = UNSET
    monthly_fee: PolicyFeePeriodic | Unset = UNSET
    returned_payment: PolicyFeePayment | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        annual_fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.annual_fee, Unset):
            annual_fee = self.annual_fee.to_dict()

        foreign_transaction_fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.foreign_transaction_fee, Unset):
            foreign_transaction_fee = self.foreign_transaction_fee.to_dict()

        late_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.late_payment, Unset):
            late_payment = self.late_payment.to_dict()

        monthly_fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.monthly_fee, Unset):
            monthly_fee = self.monthly_fee.to_dict()

        returned_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.returned_payment, Unset):
            returned_payment = self.returned_payment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if annual_fee is not UNSET:
            field_dict["annual_fee"] = annual_fee
        if foreign_transaction_fee is not UNSET:
            field_dict["foreign_transaction_fee"] = foreign_transaction_fee
        if late_payment is not UNSET:
            field_dict["late_payment"] = late_payment
        if monthly_fee is not UNSET:
            field_dict["monthly_fee"] = monthly_fee
        if returned_payment is not UNSET:
            field_dict["returned_payment"] = returned_payment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_fee_foreign_transaction import PolicyFeeForeignTransaction
        from ..models.policy_fee_payment import PolicyFeePayment
        from ..models.policy_fee_periodic import PolicyFeePeriodic

        d = dict(src_dict)
        _annual_fee = d.pop("annual_fee", UNSET)
        annual_fee: PolicyFeePeriodic | Unset
        if isinstance(_annual_fee, Unset):
            annual_fee = UNSET
        else:
            annual_fee = PolicyFeePeriodic.from_dict(_annual_fee)

        _foreign_transaction_fee = d.pop("foreign_transaction_fee", UNSET)
        foreign_transaction_fee: PolicyFeeForeignTransaction | Unset
        if isinstance(_foreign_transaction_fee, Unset):
            foreign_transaction_fee = UNSET
        else:
            foreign_transaction_fee = PolicyFeeForeignTransaction.from_dict(_foreign_transaction_fee)

        _late_payment = d.pop("late_payment", UNSET)
        late_payment: PolicyFeePayment | Unset
        if isinstance(_late_payment, Unset):
            late_payment = UNSET
        else:
            late_payment = PolicyFeePayment.from_dict(_late_payment)

        _monthly_fee = d.pop("monthly_fee", UNSET)
        monthly_fee: PolicyFeePeriodic | Unset
        if isinstance(_monthly_fee, Unset):
            monthly_fee = UNSET
        else:
            monthly_fee = PolicyFeePeriodic.from_dict(_monthly_fee)

        _returned_payment = d.pop("returned_payment", UNSET)
        returned_payment: PolicyFeePayment | Unset
        if isinstance(_returned_payment, Unset):
            returned_payment = UNSET
        else:
            returned_payment = PolicyFeePayment.from_dict(_returned_payment)

        policy_fee_account = cls(
            annual_fee=annual_fee,
            foreign_transaction_fee=foreign_transaction_fee,
            late_payment=late_payment,
            monthly_fee=monthly_fee,
            returned_payment=returned_payment,
        )

        policy_fee_account.additional_properties = d
        return policy_fee_account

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
