from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.merchant_scope import MerchantScope
    from ..models.spend_control_association import SpendControlAssociation


T = TypeVar("T", bound="AuthControlUpdateRequest")


@_attrs_define
class AuthControlUpdateRequest:
    """
    Attributes:
        token (str):
        active (bool | Unset):  Default: True.
        association (SpendControlAssociation | Unset): Defines the group of users to which the velocity control applies.
        end_time (datetime.datetime | Unset):
        merchant_scope (MerchantScope | Unset): Defines the group of merchants to which the velocity control applies.

            Populate no more than one field of the `merchant_scope` object.
            If no fields are populated, the velocity control applies to all merchants.
        name (str | Unset):
        start_time (datetime.datetime | Unset):
    """

    token: str
    active: bool | Unset = True
    association: SpendControlAssociation | Unset = UNSET
    end_time: datetime.datetime | Unset = UNSET
    merchant_scope: MerchantScope | Unset = UNSET
    name: str | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        active = self.active

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        merchant_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant_scope, Unset):
            merchant_scope = self.merchant_scope.to_dict()

        name = self.name

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if association is not UNSET:
            field_dict["association"] = association
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if merchant_scope is not UNSET:
            field_dict["merchant_scope"] = merchant_scope
        if name is not UNSET:
            field_dict["name"] = name
        if start_time is not UNSET:
            field_dict["start_time"] = start_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.merchant_scope import MerchantScope
        from ..models.spend_control_association import SpendControlAssociation

        d = dict(src_dict)
        token = d.pop("token")

        active = d.pop("active", UNSET)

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

        _merchant_scope = d.pop("merchant_scope", UNSET)
        merchant_scope: MerchantScope | Unset
        if isinstance(_merchant_scope, Unset):
            merchant_scope = UNSET
        else:
            merchant_scope = MerchantScope.from_dict(_merchant_scope)

        name = d.pop("name", UNSET)

        _start_time = d.pop("start_time", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)

        auth_control_update_request = cls(
            token=token,
            active=active,
            association=association,
            end_time=end_time,
            merchant_scope=merchant_scope,
            name=name,
            start_time=start_time,
        )

        auth_control_update_request.additional_properties = d
        return auth_control_update_request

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
