from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bundle_resource_status import BundleResourceStatus

T = TypeVar("T", bound="BundleTransitionReq")


@_attrs_define
class BundleTransitionReq:
    """Contains information on a bundle transition.

    Attributes:
        status (BundleResourceStatus): Status of the bundle.

            * `DRAFT` - The bundle is in the process of being created.
            * `PENDING_APPROVAL` - The bundle has been created and is awaiting approval.
            * `SENT_FOR_REVISION` - The bundle has been returned for revision.
            * `ACTIVE` - The bundle is active.
            * `REJECTED` - The bundle has been rejected; this status cannot be changed.
            * `ARCHIVED` - The previously active bundle has been archived.
            * `APPROVED` - The bundle has been approved (after having been sent for approval).
    """

    status: BundleResourceStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = BundleResourceStatus(d.pop("status"))

        bundle_transition_req = cls(
            status=status,
        )

        bundle_transition_req.additional_properties = d
        return bundle_transition_req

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
