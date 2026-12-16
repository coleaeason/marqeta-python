from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dispute_status import DisputeStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DisputeTransitionResponse")


@_attrs_define
class DisputeTransitionResponse:
    """Information about a transaction dispute update request.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the dispute was updated.
        amount (float): Amount of the updated dispute, based on the resolution.
        created_time (datetime.datetime): Date and time when the dispute update was created on Marqeta's credit
            platform, in UTC.
        status (DisputeStatus): Status of the dispute.

            * `ACTIVE` - The dispute is active and awaiting resolution.
            * `REVERSED` - The dispute has been reversed and is no longer active.
            * `AH_WON` - The account holder won the dispute.
            * `AH_LOST` - The account holder lost the dispute.
        token (str): Unique identifier of the dispute update.
        notes (str | Unset): Additional information on the dispute update (for example, a reason for the dispute
            update).
    """

    account_token: str
    amount: float
    created_time: datetime.datetime
    status: DisputeStatus
    token: str
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        amount = self.amount

        created_time = self.created_time.isoformat()

        status = self.status.value

        token = self.token

        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "amount": amount,
                "created_time": created_time,
                "status": status,
                "token": token,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        status = DisputeStatus(d.pop("status"))

        token = d.pop("token")

        notes = d.pop("notes", UNSET)

        dispute_transition_response = cls(
            account_token=account_token,
            amount=amount,
            created_time=created_time,
            status=status,
            token=token,
            notes=notes,
        )

        dispute_transition_response.additional_properties = d
        return dispute_transition_response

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
