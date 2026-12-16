from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.result import Result


T = TypeVar("T", bound="KycResponse")


@_attrs_define
class KycResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        business_token (str | Unset):
        manual_override (bool | Unset):  Default: False.
        notes (str | Unset):
        reference_id (str | Unset):
        result (Result | Unset):
        token (str | Unset):
        user_token (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    business_token: str | Unset = UNSET
    manual_override: bool | Unset = False
    notes: str | Unset = UNSET
    reference_id: str | Unset = UNSET
    result: Result | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        business_token = self.business_token

        manual_override = self.manual_override

        notes = self.notes

        reference_id = self.reference_id

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        token = self.token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if manual_override is not UNSET:
            field_dict["manual_override"] = manual_override
        if notes is not UNSET:
            field_dict["notes"] = notes
        if reference_id is not UNSET:
            field_dict["reference_id"] = reference_id
        if result is not UNSET:
            field_dict["result"] = result
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result import Result

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        business_token = d.pop("business_token", UNSET)

        manual_override = d.pop("manual_override", UNSET)

        notes = d.pop("notes", UNSET)

        reference_id = d.pop("reference_id", UNSET)

        _result = d.pop("result", UNSET)
        result: Result | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = Result.from_dict(_result)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        kyc_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            business_token=business_token,
            manual_override=manual_override,
            notes=notes,
            reference_id=reference_id,
            result=result,
            token=token,
            user_token=user_token,
        )

        kyc_response.additional_properties = d
        return kyc_response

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
