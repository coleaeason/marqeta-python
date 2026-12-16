from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bin_prefix_request_status import BinPrefixRequestStatus

T = TypeVar("T", bound="BinPrefixRequest")


@_attrs_define
class BinPrefixRequest:
    """
    Attributes:
        bin_prefix (str): 6-14 digit BIN prefix Example: 411111111.
        status (BinPrefixRequestStatus): Status of this BIN prefix Example: ACTIVE.
    """

    bin_prefix: str
    status: BinPrefixRequestStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bin_prefix = self.bin_prefix

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bin_prefix": bin_prefix,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bin_prefix = d.pop("bin_prefix")

        status = BinPrefixRequestStatus(d.pop("status"))

        bin_prefix_request = cls(
            bin_prefix=bin_prefix,
            status=status,
        )

        bin_prefix_request.additional_properties = d
        return bin_prefix_request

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
