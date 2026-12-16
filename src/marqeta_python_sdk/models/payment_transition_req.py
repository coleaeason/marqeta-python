from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.payment_status import PaymentStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.refund_details import RefundDetails


T = TypeVar("T", bound="PaymentTransitionReq")


@_attrs_define
class PaymentTransitionReq:
    """Request used to transition the status of a payment.

    Attributes:
        status (PaymentStatus): Current status of the payment or refund.
        refund_details (RefundDetails | Unset): Contains details for a refund.
        token (str | Unset): Unique identifier of the payment status transition.
        waive_returned_payment_fee (bool | Unset): A value of `true` indicates that a returned payment fee should not be
            applied if one is applicable. This is false by default. This field is only considered during a transition to
            either `REFUNDED` or `RETURNED`
    """

    status: PaymentStatus
    refund_details: RefundDetails | Unset = UNSET
    token: str | Unset = UNSET
    waive_returned_payment_fee: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        refund_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.refund_details, Unset):
            refund_details = self.refund_details.to_dict()

        token = self.token

        waive_returned_payment_fee = self.waive_returned_payment_fee

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if refund_details is not UNSET:
            field_dict["refund_details"] = refund_details
        if token is not UNSET:
            field_dict["token"] = token
        if waive_returned_payment_fee is not UNSET:
            field_dict["waive_returned_payment_fee"] = waive_returned_payment_fee

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.refund_details import RefundDetails

        d = dict(src_dict)
        status = PaymentStatus(d.pop("status"))

        _refund_details = d.pop("refund_details", UNSET)
        refund_details: RefundDetails | Unset
        if isinstance(_refund_details, Unset):
            refund_details = UNSET
        else:
            refund_details = RefundDetails.from_dict(_refund_details)

        token = d.pop("token", UNSET)

        waive_returned_payment_fee = d.pop("waive_returned_payment_fee", UNSET)

        payment_transition_req = cls(
            status=status,
            refund_details=refund_details,
            token=token,
            waive_returned_payment_fee=waive_returned_payment_fee,
        )

        payment_transition_req.additional_properties = d
        return payment_transition_req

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
