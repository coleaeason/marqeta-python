from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dispute_status import DisputeStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.migrate_dispute_interest_adjustment import MigrateDisputeInterestAdjustment


T = TypeVar("T", bound="DisputeTransitionReq")


@_attrs_define
class DisputeTransitionReq:
    """Information about a transaction dispute update request.

    Attributes:
        amount (float): Updated amount of the dispute, based on the resolution.
        status (DisputeStatus): Status of the dispute.

            * `ACTIVE` - The dispute is active and awaiting resolution.
            * `REVERSED` - The dispute has been reversed and is no longer active.
            * `AH_WON` - The account holder won the dispute.
            * `AH_LOST` - The account holder lost the dispute.
        interest_adjustments (list[MigrateDisputeInterestAdjustment] | Unset): List of interest adjustments and their
            effective times, if applicable.
            Note that this typically only applies for a cross-cycle activity, such as a dispute or payment.
        notes (str | Unset): Additional information on the dispute update (for example, a reason for the dispute
            update).
        source_created_time (datetime.datetime | Unset): Date and time when the dispute occurred.
        token (str | Unset): Unique identifier of the dispute update.
    """

    amount: float
    status: DisputeStatus
    interest_adjustments: list[MigrateDisputeInterestAdjustment] | Unset = UNSET
    notes: str | Unset = UNSET
    source_created_time: datetime.datetime | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        status = self.status.value

        interest_adjustments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interest_adjustments, Unset):
            interest_adjustments = []
            for interest_adjustments_item_data in self.interest_adjustments:
                interest_adjustments_item = interest_adjustments_item_data.to_dict()
                interest_adjustments.append(interest_adjustments_item)

        notes = self.notes

        source_created_time: str | Unset = UNSET
        if not isinstance(self.source_created_time, Unset):
            source_created_time = self.source_created_time.isoformat()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "status": status,
            }
        )
        if interest_adjustments is not UNSET:
            field_dict["interest_adjustments"] = interest_adjustments
        if notes is not UNSET:
            field_dict["notes"] = notes
        if source_created_time is not UNSET:
            field_dict["source_created_time"] = source_created_time
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.migrate_dispute_interest_adjustment import MigrateDisputeInterestAdjustment

        d = dict(src_dict)
        amount = d.pop("amount")

        status = DisputeStatus(d.pop("status"))

        _interest_adjustments = d.pop("interest_adjustments", UNSET)
        interest_adjustments: list[MigrateDisputeInterestAdjustment] | Unset = UNSET
        if _interest_adjustments is not UNSET:
            interest_adjustments = []
            for interest_adjustments_item_data in _interest_adjustments:
                interest_adjustments_item = MigrateDisputeInterestAdjustment.from_dict(interest_adjustments_item_data)

                interest_adjustments.append(interest_adjustments_item)

        notes = d.pop("notes", UNSET)

        _source_created_time = d.pop("source_created_time", UNSET)
        source_created_time: datetime.datetime | Unset
        if isinstance(_source_created_time, Unset):
            source_created_time = UNSET
        else:
            source_created_time = datetime.datetime.fromisoformat(_source_created_time)

        token = d.pop("token", UNSET)

        dispute_transition_req = cls(
            amount=amount,
            status=status,
            interest_adjustments=interest_adjustments,
            notes=notes,
            source_created_time=source_created_time,
            token=token,
        )

        dispute_transition_req.additional_properties = d
        return dispute_transition_req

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
