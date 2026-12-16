from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.identification_request_model_type import IdentificationRequestModelType
from ..types import UNSET, Unset

T = TypeVar("T", bound="IdentificationRequestModel")


@_attrs_define
class IdentificationRequestModel:
    """Contains identifications associated with the cardholder.

    Attributes:
        type_ (IdentificationRequestModelType): Type of identification.

            *NOTE:* Full Social Security Number (SSN) is required for US-based user cardholder KYC verification, using the
            `SSN` type.
            Full Employer Identification Number (EIN) is required for business cardholder KYC verification, using the
            `BUSINESS_TAX_ID` or `BUSINESS_NUMBER` type.
            For business directors, use one of SSN, TIN, SIN, or NIN.
            Nine digits only, no delimiters.
            `123456789`, for example.
        expiration_date (str | Unset): Expiration date of the identification, if applicable.
        issuing_country (str | Unset):
        value (str | Unset): Number associated with the identification.
    """

    type_: IdentificationRequestModelType
    expiration_date: str | Unset = UNSET
    issuing_country: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        expiration_date = self.expiration_date

        issuing_country = self.issuing_country

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if expiration_date is not UNSET:
            field_dict["expiration_date"] = expiration_date
        if issuing_country is not UNSET:
            field_dict["issuing_country"] = issuing_country
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = IdentificationRequestModelType(d.pop("type"))

        expiration_date = d.pop("expiration_date", UNSET)

        issuing_country = d.pop("issuing_country", UNSET)

        value = d.pop("value", UNSET)

        identification_request_model = cls(
            type_=type_,
            expiration_date=expiration_date,
            issuing_country=issuing_country,
            value=value,
        )

        identification_request_model.additional_properties = d
        return identification_request_model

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
