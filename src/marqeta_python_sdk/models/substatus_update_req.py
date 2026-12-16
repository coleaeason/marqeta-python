from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.substatus_update_req_channel import SubstatusUpdateReqChannel
from ..models.substatus_update_req_state import SubstatusUpdateReqState
from ..types import UNSET, Unset

T = TypeVar("T", bound="SubstatusUpdateReq")


@_attrs_define
class SubstatusUpdateReq:
    """Contains information relevant to deactivating a substatus.

    Attributes:
        state (SubstatusUpdateReqState): New state of the substatus.

            * `INACTIVE` is a valid state for substatuses `HARDSHIP`, `FRAUD`, `MLA`, `SCRA`, `DECEASED`, `BLOCKED`,
            `CEASE_AND_DESIST`, `OPT_OUT`, and `POWER_OF_ATTORNEY`.
            * `DECEASED_CONFIRMED` is a valid state for substatus `DECEASED`.
            * `FRAUD_CONFIRMED` is a valid state for substatus `FRAUD`.
            * `BANKRUPTCY_WITHDRAWN`, `BANKRUPTCY_REAFFIRMED`, `BANKRUPTCY_REAFFIRM_RESCINDED`, `BANKRUPTCY_DISCHARGED`,
            `BANKRUPTCY_DISMISSED`, `BANKRUPTCY_FILED_INACTIVE`, `BANKRUPTCY_WITHDRAWN_INACTIVE`,
            `BANKRUPTCY_REAFFIRMED_INACTIVE`, `BANKRUPTCY_REAFFIRM_RESCINDED_INACTIVE`, `BANKRUPTCY_DISCHARGED_INACTIVE`,
            and `BANKRUPTCY_DISMISSED_INACTIVE` states are applicable to `BANKRUPTCY`.
        channel (SubstatusUpdateReqChannel | Unset): The mechanism by which a state designation was applied to a
            substatus.
            If no value is set, then it defaults to `API`.

            * `ADMIN` - Indicates that the state of the substatus was added through the Marqeta Dashboard.
            * `API` - Indicates that you initiated the update of the substatus through the Core API.
            Use this value when creating a card transition with an API `POST` request.
            * `FRAUD` - Indicates that either Marqeta or the card network has determined that the account is fraudulent.
            * `SYSTEM` - Indicates that the substatus update was initiated by Marqeta.
            For example, Marqeta determined during application decisioning that the applicant is `MLA`.
        created_by (str | Unset): User who created the substatus event.
        effective_date (datetime.datetime | Unset): Date and time when the state of the substatus is effective, in UTC.
        reason (str | Unset): Reason for applying the state to the substatus.
    """

    state: SubstatusUpdateReqState
    channel: SubstatusUpdateReqChannel | Unset = UNSET
    created_by: str | Unset = UNSET
    effective_date: datetime.datetime | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        created_by = self.created_by

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = SubstatusUpdateReqState(d.pop("state"))

        _channel = d.pop("channel", UNSET)
        channel: SubstatusUpdateReqChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = SubstatusUpdateReqChannel(_channel)

        created_by = d.pop("created_by", UNSET)

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.datetime | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.datetime.fromisoformat(_effective_date)

        reason = d.pop("reason", UNSET)

        substatus_update_req = cls(
            state=state,
            channel=channel,
            created_by=created_by,
            effective_date=effective_date,
            reason=reason,
        )

        substatus_update_req.additional_properties = d
        return substatus_update_req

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
