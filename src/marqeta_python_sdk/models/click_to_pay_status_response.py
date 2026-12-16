from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.click_to_pay_status_response_status import ClickToPayStatusResponseStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ClickToPayStatusResponse")


@_attrs_define
class ClickToPayStatusResponse:
    """
    Attributes:
        status (ClickToPayStatusResponseStatus | Unset): The status of the Click to Pay request.

            * `SUCCESS`: The Click to Pay request was successful.
            * `FAILED`: The Click to Pay request failed.
            * `RECEIVED`: The Click to Pay request was received.
        token (str | Unset): Unique identifier of the Click to Pay request, used to track the status of the request.
        token_reference_id (str | Unset): Unique identifier of the digital wallet token within the card network.
    """

    status: ClickToPayStatusResponseStatus | Unset = UNSET
    token: str | Unset = UNSET
    token_reference_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        token_reference_id = self.token_reference_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if token_reference_id is not UNSET:
            field_dict["token_reference_id"] = token_reference_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ClickToPayStatusResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ClickToPayStatusResponseStatus(_status)

        token = d.pop("token", UNSET)

        token_reference_id = d.pop("token_reference_id", UNSET)

        click_to_pay_status_response = cls(
            status=status,
            token=token,
            token_reference_id=token_reference_id,
        )

        click_to_pay_status_response.additional_properties = d
        return click_to_pay_status_response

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
