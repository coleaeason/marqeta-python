from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AdsConsent")


@_attrs_define
class AdsConsent:
    """Visa Alias Directory Service (ADS) consent information.

    Attributes:
        presenter (str): Presenter of the Visa Alias Directory Service (ADS) consent.
        valid_from_date_time (datetime.datetime): Date and time when the validity of the Visa ADS consent begins.
        version (str): Version of the Visa ADS consent.
        expiry_date_time (datetime.datetime | Unset): Date and time when the validity of the Visa ADS consent ends.

            This field is returned if it exists in the resource.
        intermediaries (list[str] | Unset): Intermediaries of the Visa ADS consent.
    """

    presenter: str
    valid_from_date_time: datetime.datetime
    version: str
    expiry_date_time: datetime.datetime | Unset = UNSET
    intermediaries: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        presenter = self.presenter

        valid_from_date_time = self.valid_from_date_time.isoformat()

        version = self.version

        expiry_date_time: str | Unset = UNSET
        if not isinstance(self.expiry_date_time, Unset):
            expiry_date_time = self.expiry_date_time.isoformat()

        intermediaries: list[str] | Unset = UNSET
        if not isinstance(self.intermediaries, Unset):
            intermediaries = self.intermediaries

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "presenter": presenter,
                "validFromDateTime": valid_from_date_time,
                "version": version,
            }
        )
        if expiry_date_time is not UNSET:
            field_dict["expiryDateTime"] = expiry_date_time
        if intermediaries is not UNSET:
            field_dict["intermediaries"] = intermediaries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        presenter = d.pop("presenter")

        valid_from_date_time = datetime.datetime.fromisoformat(d.pop("validFromDateTime"))

        version = d.pop("version")

        _expiry_date_time = d.pop("expiryDateTime", UNSET)
        expiry_date_time: datetime.datetime | Unset
        if isinstance(_expiry_date_time, Unset):
            expiry_date_time = UNSET
        else:
            expiry_date_time = datetime.datetime.fromisoformat(_expiry_date_time)

        intermediaries = cast(list[str], d.pop("intermediaries", UNSET))

        ads_consent = cls(
            presenter=presenter,
            valid_from_date_time=valid_from_date_time,
            version=version,
            expiry_date_time=expiry_date_time,
            intermediaries=intermediaries,
        )

        ads_consent.additional_properties = d
        return ads_consent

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
