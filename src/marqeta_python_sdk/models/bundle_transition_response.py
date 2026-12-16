from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bundle_resource_status import BundleResourceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BundleTransitionResponse")


@_attrs_define
class BundleTransitionResponse:
    """Contains information on a bundle transition.

    Attributes:
        bundle_token (str | Unset): Unique identifier of the bundle.
        created_time (datetime.datetime | Unset): Date and time when the bundle was changed the status on Marqeta's
            credit platform, in UTC.
        original_status (BundleResourceStatus | Unset): Status of the bundle.

            * `DRAFT` - The bundle is in the process of being created.
            * `PENDING_APPROVAL` - The bundle has been created and is awaiting approval.
            * `SENT_FOR_REVISION` - The bundle has been returned for revision.
            * `ACTIVE` - The bundle is active.
            * `REJECTED` - The bundle has been rejected; this status cannot be changed.
            * `ARCHIVED` - The previously active bundle has been archived.
            * `APPROVED` - The bundle has been approved (after having been sent for approval).
        status (BundleResourceStatus | Unset): Status of the bundle.

            * `DRAFT` - The bundle is in the process of being created.
            * `PENDING_APPROVAL` - The bundle has been created and is awaiting approval.
            * `SENT_FOR_REVISION` - The bundle has been returned for revision.
            * `ACTIVE` - The bundle is active.
            * `REJECTED` - The bundle has been rejected; this status cannot be changed.
            * `ARCHIVED` - The previously active bundle has been archived.
            * `APPROVED` - The bundle has been approved (after having been sent for approval).
        token (str | Unset): Unique identifier of the bundle transition.
    """

    bundle_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    original_status: BundleResourceStatus | Unset = UNSET
    status: BundleResourceStatus | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bundle_token = self.bundle_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        original_status: str | Unset = UNSET
        if not isinstance(self.original_status, Unset):
            original_status = self.original_status.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bundle_token is not UNSET:
            field_dict["bundle_token"] = bundle_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if original_status is not UNSET:
            field_dict["original_status"] = original_status
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bundle_token = d.pop("bundle_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _original_status = d.pop("original_status", UNSET)
        original_status: BundleResourceStatus | Unset
        if isinstance(_original_status, Unset):
            original_status = UNSET
        else:
            original_status = BundleResourceStatus(_original_status)

        _status = d.pop("status", UNSET)
        status: BundleResourceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BundleResourceStatus(_status)

        token = d.pop("token", UNSET)

        bundle_transition_response = cls(
            bundle_token=bundle_token,
            created_time=created_time,
            original_status=original_status,
            status=status,
            token=token,
        )

        bundle_transition_response.additional_properties = d
        return bundle_transition_response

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
