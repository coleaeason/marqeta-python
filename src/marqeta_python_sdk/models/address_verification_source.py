from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avs_information import AvsInformation
    from ..models.response import Response


T = TypeVar("T", bound="AddressVerificationSource")


@_attrs_define
class AddressVerificationSource:
    """Contains address verification data consisting of address data entered by the cardholder, address data held by the
    Marqeta platform, and an assertion by the Marqeta platform as to whether the two sets of data match.

        Attributes:
            on_file (AvsInformation | Unset): Contains address verification information.
            response (Response | Unset): Response codes and memos for account name verification, address verification, card
                security verification, and transactions.
    """

    on_file: AvsInformation | Unset = UNSET
    response: Response | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        on_file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.on_file, Unset):
            on_file = self.on_file.to_dict()

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if on_file is not UNSET:
            field_dict["on_file"] = on_file
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avs_information import AvsInformation
        from ..models.response import Response

        d = dict(src_dict)
        _on_file = d.pop("on_file", UNSET)
        on_file: AvsInformation | Unset
        if isinstance(_on_file, Unset):
            on_file = UNSET
        else:
            on_file = AvsInformation.from_dict(_on_file)

        _response = d.pop("response", UNSET)
        response: Response | Unset
        if isinstance(_response, Unset):
            response = UNSET
        else:
            response = Response.from_dict(_response)

        address_verification_source = cls(
            on_file=on_file,
            response=response,
        )

        address_verification_source.additional_properties = d
        return address_verification_source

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
