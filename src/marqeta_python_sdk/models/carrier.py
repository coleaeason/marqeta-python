from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Carrier")


@_attrs_define
class Carrier:
    """Specifies attributes of the card carrier.

    Attributes:
        logo_file (str | Unset): Specifies an image to display on the card carrier.
        logo_thumbnail_file (str | Unset): Specifies a thumbnail-sized rendering of the image specified in the
            `logo_file` field.
        message_file (str | Unset): Specifies a text file containing a custom message to print on the card carrier.
        message_line (str | Unset): Specifies a custom message that appears on the card carrier.
        message_line_2 (str | Unset): Specifies the second line of a custom message that appears on the card carrier.
        template_id (str | Unset): Specifies the card carrier template to use.
    """

    logo_file: str | Unset = UNSET
    logo_thumbnail_file: str | Unset = UNSET
    message_file: str | Unset = UNSET
    message_line: str | Unset = UNSET
    message_line_2: str | Unset = UNSET
    template_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        logo_file = self.logo_file

        logo_thumbnail_file = self.logo_thumbnail_file

        message_file = self.message_file

        message_line = self.message_line

        message_line_2 = self.message_line_2

        template_id = self.template_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if logo_file is not UNSET:
            field_dict["logo_file"] = logo_file
        if logo_thumbnail_file is not UNSET:
            field_dict["logo_thumbnail_file"] = logo_thumbnail_file
        if message_file is not UNSET:
            field_dict["message_file"] = message_file
        if message_line is not UNSET:
            field_dict["message_line"] = message_line
        if message_line_2 is not UNSET:
            field_dict["message_line_2"] = message_line_2
        if template_id is not UNSET:
            field_dict["template_id"] = template_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        logo_file = d.pop("logo_file", UNSET)

        logo_thumbnail_file = d.pop("logo_thumbnail_file", UNSET)

        message_file = d.pop("message_file", UNSET)

        message_line = d.pop("message_line", UNSET)

        message_line_2 = d.pop("message_line_2", UNSET)

        template_id = d.pop("template_id", UNSET)

        carrier = cls(
            logo_file=logo_file,
            logo_thumbnail_file=logo_thumbnail_file,
            message_file=message_file,
            message_line=message_line,
            message_line_2=message_line_2,
            template_id=template_id,
        )

        carrier.additional_properties = d
        return carrier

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
