from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.refund_status import RefundStatus

T = TypeVar("T", bound="RefundTransitionResponse")


@_attrs_define
class RefundTransitionResponse:
    """Response containing refund transition information.

    Attributes:
        account_token (str): Unique identifier of the credit account on which you want to transition a refund status.
        created_time (datetime.datetime): Date and time when the refund transition was created on Marqeta's credit
            platform, in UTC.
        refund_token (str): Unique identifier of the refund whose status you want to transition.
        status (RefundStatus): Current status of the refund.
        token (str): Unique identifier of the refund status transition.
    """

    account_token: str
    created_time: datetime.datetime
    refund_token: str
    status: RefundStatus
    token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        created_time = self.created_time.isoformat()

        refund_token = self.refund_token

        status = self.status.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "created_time": created_time,
                "refund_token": refund_token,
                "status": status,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        refund_token = d.pop("refund_token")

        status = RefundStatus(d.pop("status"))

        token = d.pop("token")

        refund_transition_response = cls(
            account_token=account_token,
            created_time=created_time,
            refund_token=refund_token,
            status=status,
            token=token,
        )

        refund_transition_response.additional_properties = d
        return refund_transition_response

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
