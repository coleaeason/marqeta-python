from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserCardHolderSearchModel")


@_attrs_define
class UserCardHolderSearchModel:
    """
    Attributes:
        dda (str | Unset): Performs a match on the specified deposit account number.
            Send a `GET` request to `/directdeposits/accounts/{user_token}` to retrieve the deposit account number for a
            specific cardholder.
        email (str | Unset): Performs a non-case-sensitive, exact match on the cardholder's `email` field.
        first_name (str | Unset): Performs a non-case-sensitive match on the cardholder's `first_name` field.
            Matching is partial on the beginning of the name.
            For example, a match on "Alex" returns both "Alex" and "Alexander".
        last_name (str | Unset): Performs a non-case-sensitive match on the cardholder's `last_name` field.
            Matching is partial on the beginning of the name.
            For example, a match on "Smith" returns both "Smith" and "Smithfield".
        phone (str | Unset): Performs a match on the cardholder's `phone` field.
        ssn (str | Unset): Performs a match on the cardholder's identification number.
    """

    dda: str | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    phone: str | Unset = UNSET
    ssn: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dda = self.dda

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        phone = self.phone

        ssn = self.ssn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dda is not UNSET:
            field_dict["dda"] = dda
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if ssn is not UNSET:
            field_dict["ssn"] = ssn

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dda = d.pop("dda", UNSET)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        phone = d.pop("phone", UNSET)

        ssn = d.pop("ssn", UNSET)

        user_card_holder_search_model = cls(
            dda=dda,
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            ssn=ssn,
        )

        user_card_holder_search_model.additional_properties = d
        return user_card_holder_search_model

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
