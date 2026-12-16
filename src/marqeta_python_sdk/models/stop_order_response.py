from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StopOrderResponse")


@_attrs_define
class StopOrderResponse:
    """
    Attributes:
        card_token (str): Card token
        created_time (datetime.datetime): Creation timestamp
        duration (int): Duration value
        duration_unit (str): Duration unit (MONTH or YEAR)
        expiry_time (datetime.datetime): Expiration timestamp
        last_modified_time (datetime.datetime): Last modified timestamp
        merchant_id (str): Merchant ID
        status (str): Status of the stop order
        stop_order_token (str): Unique token for the stop order
        stop_reason (str): Reason for stop order
        transaction_token (str): Transaction token
        user_token (str): Cardholder user token
        merchant_name (str | Unset): Merchant name
        reason_description (str | Unset): Optional description for the reason
        update_reason (str | Unset): Reason for updating order
    """

    card_token: str
    created_time: datetime.datetime
    duration: int
    duration_unit: str
    expiry_time: datetime.datetime
    last_modified_time: datetime.datetime
    merchant_id: str
    status: str
    stop_order_token: str
    stop_reason: str
    transaction_token: str
    user_token: str
    merchant_name: str | Unset = UNSET
    reason_description: str | Unset = UNSET
    update_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_token = self.card_token

        created_time = self.created_time.isoformat()

        duration = self.duration

        duration_unit = self.duration_unit

        expiry_time = self.expiry_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        merchant_id = self.merchant_id

        status = self.status

        stop_order_token = self.stop_order_token

        stop_reason = self.stop_reason

        transaction_token = self.transaction_token

        user_token = self.user_token

        merchant_name = self.merchant_name

        reason_description = self.reason_description

        update_reason = self.update_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_token": card_token,
                "created_time": created_time,
                "duration": duration,
                "duration_unit": duration_unit,
                "expiry_time": expiry_time,
                "last_modified_time": last_modified_time,
                "merchant_id": merchant_id,
                "status": status,
                "stop_order_token": stop_order_token,
                "stop_reason": stop_reason,
                "transaction_token": transaction_token,
                "user_token": user_token,
            }
        )
        if merchant_name is not UNSET:
            field_dict["merchant_name"] = merchant_name
        if reason_description is not UNSET:
            field_dict["reason_description"] = reason_description
        if update_reason is not UNSET:
            field_dict["update_reason"] = update_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_token = d.pop("card_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        duration = d.pop("duration")

        duration_unit = d.pop("duration_unit")

        expiry_time = datetime.datetime.fromisoformat(d.pop("expiry_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        merchant_id = d.pop("merchant_id")

        status = d.pop("status")

        stop_order_token = d.pop("stop_order_token")

        stop_reason = d.pop("stop_reason")

        transaction_token = d.pop("transaction_token")

        user_token = d.pop("user_token")

        merchant_name = d.pop("merchant_name", UNSET)

        reason_description = d.pop("reason_description", UNSET)

        update_reason = d.pop("update_reason", UNSET)

        stop_order_response = cls(
            card_token=card_token,
            created_time=created_time,
            duration=duration,
            duration_unit=duration_unit,
            expiry_time=expiry_time,
            last_modified_time=last_modified_time,
            merchant_id=merchant_id,
            status=status,
            stop_order_token=stop_order_token,
            stop_reason=stop_reason,
            transaction_token=transaction_token,
            user_token=user_token,
            merchant_name=merchant_name,
            reason_description=reason_description,
            update_reason=update_reason,
        )

        stop_order_response.additional_properties = d
        return stop_order_response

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
