from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MediaContent")


@_attrs_define
class MediaContent:
    """
    Attributes:
        data (str | Unset): Media data content.
        height (str | Unset): Height of non-SVG image asset.
            Specified in pixels.
        type_ (str | Unset): Type of media.
            Specified as Multipurpose Internet Mail Extension (MIME).

            Supported media types include:

            * application/pdf
            * image/png
            * image/svg+xml
            * text/plain
            * text/html
        width (str | Unset): Width of non-SVG image asset.
            Specified in pixels.
    """

    data: str | Unset = UNSET
    height: str | Unset = UNSET
    type_: str | Unset = UNSET
    width: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = self.data

        height = self.height

        type_ = self.type_

        width = self.width

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if height is not UNSET:
            field_dict["height"] = height
        if type_ is not UNSET:
            field_dict["type"] = type_
        if width is not UNSET:
            field_dict["width"] = width

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data = d.pop("data", UNSET)

        height = d.pop("height", UNSET)

        type_ = d.pop("type", UNSET)

        width = d.pop("width", UNSET)

        media_content = cls(
            data=data,
            height=height,
            type_=type_,
            width=width,
        )

        media_content.additional_properties = d
        return media_content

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
