from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.identification_response_model_type import IdentificationResponseModelType
from ..types import UNSET, Unset

T = TypeVar("T", bound="IdentificationResponseModel")


@_attrs_define
class IdentificationResponseModel:
    """Contains identifications associated with the cardholder.

    Attributes:
        expiration_date (str | Unset): Expiration date of the identification, if applicable.
        issuing_country (str | Unset):
        type_ (IdentificationResponseModelType | Unset): Type of identification.
        value (str | Unset): Number associated with the identification.
    """

    expiration_date: str | Unset = UNSET
    issuing_country: str | Unset = UNSET
    type_: IdentificationResponseModelType | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expiration_date = self.expiration_date

        issuing_country = self.issuing_country

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if expiration_date is not UNSET:
            field_dict["expiration_date"] = expiration_date
        if issuing_country is not UNSET:
            field_dict["issuing_country"] = issuing_country
        if type_ is not UNSET:
            field_dict["type"] = type_
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expiration_date = d.pop("expiration_date", UNSET)

        issuing_country = d.pop("issuing_country", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: IdentificationResponseModelType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = IdentificationResponseModelType(_type_)

        value = d.pop("value", UNSET)

        identification_response_model = cls(
            expiration_date=expiration_date,
            issuing_country=issuing_country,
            type_=type_,
            value=value,
        )

        identification_response_model.additional_properties = d
        return identification_response_model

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
