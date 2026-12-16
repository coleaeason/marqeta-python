from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.spend_control_association import SpendControlAssociation


T = TypeVar("T", bound="AuthControlExemptMidsResponse")


@_attrs_define
class AuthControlExemptMidsResponse:
    """
    Attributes:
        name (str):
        active (bool | Unset):  Default: False.
        association (SpendControlAssociation | Unset): Defines the group of users to which the velocity control applies.
        created (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        last_updated (datetime.datetime | Unset):
        merchant_group_token (str | Unset): 36 char max
        mid (str | Unset):
        start_time (datetime.datetime | Unset):
        token (str | Unset):
    """

    name: str
    active: bool | Unset = False
    association: SpendControlAssociation | Unset = UNSET
    created: datetime.datetime | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    last_updated: datetime.datetime | Unset = UNSET
    merchant_group_token: str | Unset = UNSET
    mid: str | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        active = self.active

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        created: str | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        last_updated: str | Unset = UNSET
        if not isinstance(self.last_updated, Unset):
            last_updated = self.last_updated.isoformat()

        merchant_group_token = self.merchant_group_token

        mid = self.mid

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if association is not UNSET:
            field_dict["association"] = association
        if created is not UNSET:
            field_dict["created"] = created
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if last_updated is not UNSET:
            field_dict["last_updated"] = last_updated
        if merchant_group_token is not UNSET:
            field_dict["merchant_group_token"] = merchant_group_token
        if mid is not UNSET:
            field_dict["mid"] = mid
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.spend_control_association import SpendControlAssociation

        d = dict(src_dict)
        name = d.pop("name")

        active = d.pop("active", UNSET)

        _association = d.pop("association", UNSET)
        association: SpendControlAssociation | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = SpendControlAssociation.from_dict(_association)

        _created = d.pop("created", UNSET)
        created: datetime.datetime | Unset
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = datetime.datetime.fromisoformat(_created)

        _end_time = d.pop("end_time", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time, Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)

        _last_updated = d.pop("last_updated", UNSET)
        last_updated: datetime.datetime | Unset
        if isinstance(_last_updated, Unset):
            last_updated = UNSET
        else:
            last_updated = datetime.datetime.fromisoformat(_last_updated)

        merchant_group_token = d.pop("merchant_group_token", UNSET)

        mid = d.pop("mid", UNSET)

        _start_time = d.pop("start_time", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)

        token = d.pop("token", UNSET)

        auth_control_exempt_mids_response = cls(
            name=name,
            active=active,
            association=association,
            created=created,
            end_time=end_time,
            last_updated=last_updated,
            merchant_group_token=merchant_group_token,
            mid=mid,
            start_time=start_time,
            token=token,
        )

        auth_control_exempt_mids_response.additional_properties = d
        return auth_control_exempt_mids_response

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
