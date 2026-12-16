from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_code import CurrencyCode
from ..models.payment_detail_response_ach_sec_code import PaymentDetailResponseAchSecCode
from ..models.payment_detail_response_method import PaymentDetailResponseMethod
from ..models.payment_status import PaymentStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payment_allocation_response import PaymentAllocationResponse
    from ..models.payment_transition_response import PaymentTransitionResponse
    from ..models.refund_details_response_type_0 import RefundDetailsResponseType0
    from ..models.returned_details_type_0 import ReturnedDetailsType0


T = TypeVar("T", bound="PaymentDetailResponse")


@_attrs_define
class PaymentDetailResponse:
    """Response containing payment details with transition history.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the payment is made.
        amount (float): Total amount of the payment.
        created_time (datetime.datetime): Date and time when the payment was created on Marqeta's credit platform, in
            UTC.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        description (str): Description of the payment.
        hold_days (int): After a payment completes, the number of days to hold the available credit on the account
            before increasing it. Default: 0.
        method (PaymentDetailResponseMethod): Method of payment.
        status (PaymentStatus): Current status of the payment or refund.
        token (str): Unique identifier of the payment.

            If in the `detail_object`, unique identifier of the detail object.
        transitions (list[PaymentTransitionResponse]): Contains one or more `transitions` objects, which contain
            information about a payment status transition.
        updated_time (datetime.datetime): Date and time when the payment was last updated on Marqeta's credit platform,
            in UTC.
        ach_sec_code (PaymentDetailResponseAchSecCode | Unset): ACH Standard Entry Class (SEC) code for this payment.
            Only applies to ACH payments where ACH is managed by Marqeta.
        allocations (list[PaymentAllocationResponse] | Unset): List of objects that contain information about how a
            payment is allocated.
        hold_end_time (datetime.datetime | Unset): Date and time when the available credit hold is released.
        is_manually_released (bool | Unset): Whether the available credit hold was manually released for this payment.
            Default: False.
        metadata (str | Unset): Customer-defined additional information about the payment (for example, a check number).
        on_hold (bool | Unset): Whether the available credit is on hold for this payment. Default: False.
        payment_schedule_token (str | Unset): Unique identifier of the payment schedule.
        payment_source_token (str | Unset): Unique identifier of the payment source.

            Required for ACH payments.
        program_migration_time (datetime.datetime | Unset): Date and time when the statement summary was migrated to
            Marqeta's credit platform, in UTC.

            The value of this field is `null` if it has not been migrated.
        refund_details (None | RefundDetailsResponseType0 | Unset): Contains details for a refund.
        returned_details (None | ReturnedDetailsType0 | Unset): Contains information on a returned payment.
        waive_returned_payment_fee (bool | Unset): A value of `true` indicates that a returned payment fee should not be
            applied.
            The default value of this field is `false`.

            This field is only considered when transitioning the status of the fee to `REFUNDED`.
    """

    account_token: str
    amount: float
    created_time: datetime.datetime
    currency_code: CurrencyCode
    description: str
    method: PaymentDetailResponseMethod
    status: PaymentStatus
    token: str
    transitions: list[PaymentTransitionResponse]
    updated_time: datetime.datetime
    hold_days: int = 0
    ach_sec_code: PaymentDetailResponseAchSecCode | Unset = UNSET
    allocations: list[PaymentAllocationResponse] | Unset = UNSET
    hold_end_time: datetime.datetime | Unset = UNSET
    is_manually_released: bool | Unset = False
    metadata: str | Unset = UNSET
    on_hold: bool | Unset = False
    payment_schedule_token: str | Unset = UNSET
    payment_source_token: str | Unset = UNSET
    program_migration_time: datetime.datetime | Unset = UNSET
    refund_details: None | RefundDetailsResponseType0 | Unset = UNSET
    returned_details: None | ReturnedDetailsType0 | Unset = UNSET
    waive_returned_payment_fee: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.refund_details_response_type_0 import RefundDetailsResponseType0
        from ..models.returned_details_type_0 import ReturnedDetailsType0

        account_token = self.account_token

        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        description = self.description

        hold_days = self.hold_days

        method = self.method.value

        status = self.status.value

        token = self.token

        transitions = []
        for transitions_item_data in self.transitions:
            transitions_item = transitions_item_data.to_dict()
            transitions.append(transitions_item)

        updated_time = self.updated_time.isoformat()

        ach_sec_code: str | Unset = UNSET
        if not isinstance(self.ach_sec_code, Unset):
            ach_sec_code = self.ach_sec_code.value

        allocations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allocations, Unset):
            allocations = []
            for allocations_item_data in self.allocations:
                allocations_item = allocations_item_data.to_dict()
                allocations.append(allocations_item)

        hold_end_time: str | Unset = UNSET
        if not isinstance(self.hold_end_time, Unset):
            hold_end_time = self.hold_end_time.isoformat()

        is_manually_released = self.is_manually_released

        metadata = self.metadata

        on_hold = self.on_hold

        payment_schedule_token = self.payment_schedule_token

        payment_source_token = self.payment_source_token

        program_migration_time: str | Unset = UNSET
        if not isinstance(self.program_migration_time, Unset):
            program_migration_time = self.program_migration_time.isoformat()

        refund_details: dict[str, Any] | None | Unset
        if isinstance(self.refund_details, Unset):
            refund_details = UNSET
        elif isinstance(self.refund_details, RefundDetailsResponseType0):
            refund_details = self.refund_details.to_dict()
        else:
            refund_details = self.refund_details

        returned_details: dict[str, Any] | None | Unset
        if isinstance(self.returned_details, Unset):
            returned_details = UNSET
        elif isinstance(self.returned_details, ReturnedDetailsType0):
            returned_details = self.returned_details.to_dict()
        else:
            returned_details = self.returned_details

        waive_returned_payment_fee = self.waive_returned_payment_fee

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "description": description,
                "hold_days": hold_days,
                "method": method,
                "status": status,
                "token": token,
                "transitions": transitions,
                "updated_time": updated_time,
            }
        )
        if ach_sec_code is not UNSET:
            field_dict["ach_sec_code"] = ach_sec_code
        if allocations is not UNSET:
            field_dict["allocations"] = allocations
        if hold_end_time is not UNSET:
            field_dict["hold_end_time"] = hold_end_time
        if is_manually_released is not UNSET:
            field_dict["is_manually_released"] = is_manually_released
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if on_hold is not UNSET:
            field_dict["on_hold"] = on_hold
        if payment_schedule_token is not UNSET:
            field_dict["payment_schedule_token"] = payment_schedule_token
        if payment_source_token is not UNSET:
            field_dict["payment_source_token"] = payment_source_token
        if program_migration_time is not UNSET:
            field_dict["program_migration_time"] = program_migration_time
        if refund_details is not UNSET:
            field_dict["refund_details"] = refund_details
        if returned_details is not UNSET:
            field_dict["returned_details"] = returned_details
        if waive_returned_payment_fee is not UNSET:
            field_dict["waive_returned_payment_fee"] = waive_returned_payment_fee

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_allocation_response import PaymentAllocationResponse
        from ..models.payment_transition_response import PaymentTransitionResponse
        from ..models.refund_details_response_type_0 import RefundDetailsResponseType0
        from ..models.returned_details_type_0 import ReturnedDetailsType0

        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        description = d.pop("description")

        hold_days = d.pop("hold_days")

        method = PaymentDetailResponseMethod(d.pop("method"))

        status = PaymentStatus(d.pop("status"))

        token = d.pop("token")

        transitions = []
        _transitions = d.pop("transitions")
        for transitions_item_data in _transitions:
            transitions_item = PaymentTransitionResponse.from_dict(transitions_item_data)

            transitions.append(transitions_item)

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        _ach_sec_code = d.pop("ach_sec_code", UNSET)
        ach_sec_code: PaymentDetailResponseAchSecCode | Unset
        if isinstance(_ach_sec_code, Unset):
            ach_sec_code = UNSET
        else:
            ach_sec_code = PaymentDetailResponseAchSecCode(_ach_sec_code)

        _allocations = d.pop("allocations", UNSET)
        allocations: list[PaymentAllocationResponse] | Unset = UNSET
        if _allocations is not UNSET:
            allocations = []
            for allocations_item_data in _allocations:
                allocations_item = PaymentAllocationResponse.from_dict(allocations_item_data)

                allocations.append(allocations_item)

        _hold_end_time = d.pop("hold_end_time", UNSET)
        hold_end_time: datetime.datetime | Unset
        if isinstance(_hold_end_time, Unset):
            hold_end_time = UNSET
        else:
            hold_end_time = datetime.datetime.fromisoformat(_hold_end_time)

        is_manually_released = d.pop("is_manually_released", UNSET)

        metadata = d.pop("metadata", UNSET)

        on_hold = d.pop("on_hold", UNSET)

        payment_schedule_token = d.pop("payment_schedule_token", UNSET)

        payment_source_token = d.pop("payment_source_token", UNSET)

        _program_migration_time = d.pop("program_migration_time", UNSET)
        program_migration_time: datetime.datetime | Unset
        if isinstance(_program_migration_time, Unset):
            program_migration_time = UNSET
        else:
            program_migration_time = datetime.datetime.fromisoformat(_program_migration_time)

        def _parse_refund_details(data: object) -> None | RefundDetailsResponseType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_refund_details_response_type_0 = RefundDetailsResponseType0.from_dict(data)

                return componentsschemas_refund_details_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RefundDetailsResponseType0 | Unset, data)

        refund_details = _parse_refund_details(d.pop("refund_details", UNSET))

        def _parse_returned_details(data: object) -> None | ReturnedDetailsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_returned_details_type_0 = ReturnedDetailsType0.from_dict(data)

                return componentsschemas_returned_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReturnedDetailsType0 | Unset, data)

        returned_details = _parse_returned_details(d.pop("returned_details", UNSET))

        waive_returned_payment_fee = d.pop("waive_returned_payment_fee", UNSET)

        payment_detail_response = cls(
            account_token=account_token,
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            description=description,
            hold_days=hold_days,
            method=method,
            status=status,
            token=token,
            transitions=transitions,
            updated_time=updated_time,
            ach_sec_code=ach_sec_code,
            allocations=allocations,
            hold_end_time=hold_end_time,
            is_manually_released=is_manually_released,
            metadata=metadata,
            on_hold=on_hold,
            payment_schedule_token=payment_schedule_token,
            payment_source_token=payment_source_token,
            program_migration_time=program_migration_time,
            refund_details=refund_details,
            returned_details=returned_details,
            waive_returned_payment_fee=waive_returned_payment_fee,
        )

        payment_detail_response.additional_properties = d
        return payment_detail_response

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
