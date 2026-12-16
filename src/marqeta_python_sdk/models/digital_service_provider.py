from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.digital_service_provider_first_authentication_factor_name import (
    DigitalServiceProviderFirstAuthenticationFactorName,
)
from ..models.digital_service_provider_second_authentication_factor_name import (
    DigitalServiceProviderSecondAuthenticationFactorName,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DigitalServiceProvider")


@_attrs_define
class DigitalServiceProvider:
    """
    Attributes:
        cvm_authentication_indicator (str | Unset):
        cvm_authentication_method (str | Unset):
        digital_service_indicator (str | Unset):
        digital_service_provider_identifier_1 (str | Unset):
        digital_service_provider_identifier_2 (str | Unset):
        digital_service_provider_type_1 (str | Unset):
        digital_service_provider_type_2 (str | Unset):
        first_authentication_factor (str | Unset):
        first_authentication_factor_name (DigitalServiceProviderFirstAuthenticationFactorName | Unset):
        second_authentication_factor (str | Unset):
        second_authentication_factor_name (DigitalServiceProviderSecondAuthenticationFactorName | Unset):
        token_service_provider_id (str | Unset):
    """

    cvm_authentication_indicator: str | Unset = UNSET
    cvm_authentication_method: str | Unset = UNSET
    digital_service_indicator: str | Unset = UNSET
    digital_service_provider_identifier_1: str | Unset = UNSET
    digital_service_provider_identifier_2: str | Unset = UNSET
    digital_service_provider_type_1: str | Unset = UNSET
    digital_service_provider_type_2: str | Unset = UNSET
    first_authentication_factor: str | Unset = UNSET
    first_authentication_factor_name: DigitalServiceProviderFirstAuthenticationFactorName | Unset = UNSET
    second_authentication_factor: str | Unset = UNSET
    second_authentication_factor_name: DigitalServiceProviderSecondAuthenticationFactorName | Unset = UNSET
    token_service_provider_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cvm_authentication_indicator = self.cvm_authentication_indicator

        cvm_authentication_method = self.cvm_authentication_method

        digital_service_indicator = self.digital_service_indicator

        digital_service_provider_identifier_1 = self.digital_service_provider_identifier_1

        digital_service_provider_identifier_2 = self.digital_service_provider_identifier_2

        digital_service_provider_type_1 = self.digital_service_provider_type_1

        digital_service_provider_type_2 = self.digital_service_provider_type_2

        first_authentication_factor = self.first_authentication_factor

        first_authentication_factor_name: str | Unset = UNSET
        if not isinstance(self.first_authentication_factor_name, Unset):
            first_authentication_factor_name = self.first_authentication_factor_name.value

        second_authentication_factor = self.second_authentication_factor

        second_authentication_factor_name: str | Unset = UNSET
        if not isinstance(self.second_authentication_factor_name, Unset):
            second_authentication_factor_name = self.second_authentication_factor_name.value

        token_service_provider_id = self.token_service_provider_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cvm_authentication_indicator is not UNSET:
            field_dict["cvm_authentication_indicator"] = cvm_authentication_indicator
        if cvm_authentication_method is not UNSET:
            field_dict["cvm_authentication_method"] = cvm_authentication_method
        if digital_service_indicator is not UNSET:
            field_dict["digital_service_indicator"] = digital_service_indicator
        if digital_service_provider_identifier_1 is not UNSET:
            field_dict["digital_service_provider_identifier_1"] = digital_service_provider_identifier_1
        if digital_service_provider_identifier_2 is not UNSET:
            field_dict["digital_service_provider_identifier_2"] = digital_service_provider_identifier_2
        if digital_service_provider_type_1 is not UNSET:
            field_dict["digital_service_provider_type_1"] = digital_service_provider_type_1
        if digital_service_provider_type_2 is not UNSET:
            field_dict["digital_service_provider_type_2"] = digital_service_provider_type_2
        if first_authentication_factor is not UNSET:
            field_dict["first_authentication_factor"] = first_authentication_factor
        if first_authentication_factor_name is not UNSET:
            field_dict["first_authentication_factor_name"] = first_authentication_factor_name
        if second_authentication_factor is not UNSET:
            field_dict["second_authentication_factor"] = second_authentication_factor
        if second_authentication_factor_name is not UNSET:
            field_dict["second_authentication_factor_name"] = second_authentication_factor_name
        if token_service_provider_id is not UNSET:
            field_dict["token_service_provider_id"] = token_service_provider_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cvm_authentication_indicator = d.pop("cvm_authentication_indicator", UNSET)

        cvm_authentication_method = d.pop("cvm_authentication_method", UNSET)

        digital_service_indicator = d.pop("digital_service_indicator", UNSET)

        digital_service_provider_identifier_1 = d.pop("digital_service_provider_identifier_1", UNSET)

        digital_service_provider_identifier_2 = d.pop("digital_service_provider_identifier_2", UNSET)

        digital_service_provider_type_1 = d.pop("digital_service_provider_type_1", UNSET)

        digital_service_provider_type_2 = d.pop("digital_service_provider_type_2", UNSET)

        first_authentication_factor = d.pop("first_authentication_factor", UNSET)

        _first_authentication_factor_name = d.pop("first_authentication_factor_name", UNSET)
        first_authentication_factor_name: DigitalServiceProviderFirstAuthenticationFactorName | Unset
        if isinstance(_first_authentication_factor_name, Unset):
            first_authentication_factor_name = UNSET
        else:
            first_authentication_factor_name = DigitalServiceProviderFirstAuthenticationFactorName(
                _first_authentication_factor_name
            )

        second_authentication_factor = d.pop("second_authentication_factor", UNSET)

        _second_authentication_factor_name = d.pop("second_authentication_factor_name", UNSET)
        second_authentication_factor_name: DigitalServiceProviderSecondAuthenticationFactorName | Unset
        if isinstance(_second_authentication_factor_name, Unset):
            second_authentication_factor_name = UNSET
        else:
            second_authentication_factor_name = DigitalServiceProviderSecondAuthenticationFactorName(
                _second_authentication_factor_name
            )

        token_service_provider_id = d.pop("token_service_provider_id", UNSET)

        digital_service_provider = cls(
            cvm_authentication_indicator=cvm_authentication_indicator,
            cvm_authentication_method=cvm_authentication_method,
            digital_service_indicator=digital_service_indicator,
            digital_service_provider_identifier_1=digital_service_provider_identifier_1,
            digital_service_provider_identifier_2=digital_service_provider_identifier_2,
            digital_service_provider_type_1=digital_service_provider_type_1,
            digital_service_provider_type_2=digital_service_provider_type_2,
            first_authentication_factor=first_authentication_factor,
            first_authentication_factor_name=first_authentication_factor_name,
            second_authentication_factor=second_authentication_factor,
            second_authentication_factor_name=second_authentication_factor_name,
            token_service_provider_id=token_service_provider_id,
        )

        digital_service_provider.additional_properties = d
        return digital_service_provider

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
