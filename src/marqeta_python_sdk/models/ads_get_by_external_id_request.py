from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_get_by_external_id_request_type import AdsGetByExternalIdRequestType

T = TypeVar("T", bound="AdsGetByExternalIdRequest")


@_attrs_define
class AdsGetByExternalIdRequest:
    """Request to get a Visa Alias by external ID.

    Attributes:
        external_id (str): External ID of the Visa Alias.
        type_ (AdsGetByExternalIdRequestType): Type of Visa Alias in the Alias Directory Service (ADS) profile.
            Visa supports phone and email as Visa Alias types that can be used in place of sensitive payment credentials.
    """

    external_id: str
    type_: AdsGetByExternalIdRequestType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        external_id = self.external_id

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "externalId": external_id,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_id = d.pop("externalId")

        type_ = AdsGetByExternalIdRequestType(d.pop("type"))

        ads_get_by_external_id_request = cls(
            external_id=external_id,
            type_=type_,
        )

        ads_get_by_external_id_request.additional_properties = d
        return ads_get_by_external_id_request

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
