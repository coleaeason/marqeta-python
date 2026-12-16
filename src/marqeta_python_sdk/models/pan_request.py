from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PanRequest")


@_attrs_define
class PanRequest:
    """
    Attributes:
        pan (str):
        cvv_number (str | Unset):
        expiration (str | Unset):
    """

    pan: str
    cvv_number: str | Unset = UNSET
    expiration: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pan = self.pan

        cvv_number = self.cvv_number

        expiration = self.expiration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pan": pan,
            }
        )
        if cvv_number is not UNSET:
            field_dict["cvv_number"] = cvv_number
        if expiration is not UNSET:
            field_dict["expiration"] = expiration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pan = d.pop("pan")

        cvv_number = d.pop("cvv_number", UNSET)

        expiration = d.pop("expiration", UNSET)

        pan_request = cls(
            pan=pan,
            cvv_number=cvv_number,
            expiration=expiration,
        )

        pan_request.additional_properties = d
        return pan_request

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
