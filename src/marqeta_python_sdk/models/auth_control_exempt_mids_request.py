from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.spend_control_association import SpendControlAssociation


T = TypeVar("T", bound="AuthControlExemptMidsRequest")


@_attrs_define
class AuthControlExemptMidsRequest:
    """
    Attributes:
        name (str):
        association (SpendControlAssociation | Unset): Defines the group of users to which the velocity control applies.
        end_time (datetime.datetime | Unset):
        merchant_group_token (str | Unset): 36 char max
        mid (str | Unset):
        start_time (datetime.datetime | Unset):
        token (str | Unset):
    """

    name: str
    association: SpendControlAssociation | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    merchant_group_token: str | Unset = UNSET
    mid: str | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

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
        if association is not UNSET:
            field_dict["association"] = association
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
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

        _association = d.pop("association", UNSET)
        association: SpendControlAssociation | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = SpendControlAssociation.from_dict(_association)

        _end_time = d.pop("end_time", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time, Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)

        merchant_group_token = d.pop("merchant_group_token", UNSET)

        mid = d.pop("mid", UNSET)

        _start_time = d.pop("start_time", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)

        token = d.pop("token", UNSET)

        auth_control_exempt_mids_request = cls(
            name=name,
            association=association,
            end_time=end_time,
            merchant_group_token=merchant_group_token,
            mid=mid,
            start_time=start_time,
            token=token,
        )

        auth_control_exempt_mids_request.additional_properties = d
        return auth_control_exempt_mids_request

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
