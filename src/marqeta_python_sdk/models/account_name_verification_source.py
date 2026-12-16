from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ani_information import AniInformation
    from ..models.response import Response


T = TypeVar("T", bound="AccountNameVerificationSource")


@_attrs_define
class AccountNameVerificationSource:
    """Contains account name verification data used to make JIT Funding decisions.

    Attributes:
        first_name (str | Unset): First or given name of the cardholder.
        last_name (str | Unset): Last or family name of the cardholder.
        middle_name (str | Unset): Middle name of the cardholder.
        on_file (AniInformation | Unset): Contains account name verification data used to make JIT Funding decisions.
        response (Response | Unset): Response codes and memos for account name verification, address verification, card
            security verification, and transactions.
    """

    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    middle_name: str | Unset = UNSET
    on_file: AniInformation | Unset = UNSET
    response: Response | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        middle_name = self.middle_name

        on_file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.on_file, Unset):
            on_file = self.on_file.to_dict()

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if on_file is not UNSET:
            field_dict["on_file"] = on_file
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ani_information import AniInformation
        from ..models.response import Response

        d = dict(src_dict)
        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        middle_name = d.pop("middle_name", UNSET)

        _on_file = d.pop("on_file", UNSET)
        on_file: AniInformation | Unset
        if isinstance(_on_file, Unset):
            on_file = UNSET
        else:
            on_file = AniInformation.from_dict(_on_file)

        _response = d.pop("response", UNSET)
        response: Response | Unset
        if isinstance(_response, Unset):
            response = UNSET
        else:
            response = Response.from_dict(_response)

        account_name_verification_source = cls(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            on_file=on_file,
            response=response,
        )

        account_name_verification_source.additional_properties = d
        return account_name_verification_source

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
