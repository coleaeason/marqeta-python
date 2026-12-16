from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TransactionOptions")


@_attrs_define
class TransactionOptions:
    """
    Attributes:
        additional_data (str | Unset):
        card_expiration_date_yymm (str | Unset):
        database_transaction_timeout (int | Unset):
        encryption_key_id (str | Unset):
        is_async (bool | Unset):  Default: False.
        pre_auth_time_limit (str | Unset):
        send_expiration_date (bool | Unset):  Default: False.
        send_field_2_pan (bool | Unset):  Default: True.
        send_track_data (bool | Unset):  Default: False.
        transaction_timeout_threshold_seconds (int | Unset):
        transaction_token (str | Unset):
    """

    additional_data: str | Unset = UNSET
    card_expiration_date_yymm: str | Unset = UNSET
    database_transaction_timeout: int | Unset = UNSET
    encryption_key_id: str | Unset = UNSET
    is_async: bool | Unset = False
    pre_auth_time_limit: str | Unset = UNSET
    send_expiration_date: bool | Unset = False
    send_field_2_pan: bool | Unset = True
    send_track_data: bool | Unset = False
    transaction_timeout_threshold_seconds: int | Unset = UNSET
    transaction_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        additional_data = self.additional_data

        card_expiration_date_yymm = self.card_expiration_date_yymm

        database_transaction_timeout = self.database_transaction_timeout

        encryption_key_id = self.encryption_key_id

        is_async = self.is_async

        pre_auth_time_limit = self.pre_auth_time_limit

        send_expiration_date = self.send_expiration_date

        send_field_2_pan = self.send_field_2_pan

        send_track_data = self.send_track_data

        transaction_timeout_threshold_seconds = self.transaction_timeout_threshold_seconds

        transaction_token = self.transaction_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if additional_data is not UNSET:
            field_dict["additional_data"] = additional_data
        if card_expiration_date_yymm is not UNSET:
            field_dict["card_expiration_date_yymm"] = card_expiration_date_yymm
        if database_transaction_timeout is not UNSET:
            field_dict["database_transaction_timeout"] = database_transaction_timeout
        if encryption_key_id is not UNSET:
            field_dict["encryption_key_id"] = encryption_key_id
        if is_async is not UNSET:
            field_dict["is_async"] = is_async
        if pre_auth_time_limit is not UNSET:
            field_dict["pre_auth_time_limit"] = pre_auth_time_limit
        if send_expiration_date is not UNSET:
            field_dict["send_expiration_date"] = send_expiration_date
        if send_field_2_pan is not UNSET:
            field_dict["send_field_2_pan"] = send_field_2_pan
        if send_track_data is not UNSET:
            field_dict["send_track_data"] = send_track_data
        if transaction_timeout_threshold_seconds is not UNSET:
            field_dict["transaction_timeout_threshold_seconds"] = transaction_timeout_threshold_seconds
        if transaction_token is not UNSET:
            field_dict["transaction_token"] = transaction_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        additional_data = d.pop("additional_data", UNSET)

        card_expiration_date_yymm = d.pop("card_expiration_date_yymm", UNSET)

        database_transaction_timeout = d.pop("database_transaction_timeout", UNSET)

        encryption_key_id = d.pop("encryption_key_id", UNSET)

        is_async = d.pop("is_async", UNSET)

        pre_auth_time_limit = d.pop("pre_auth_time_limit", UNSET)

        send_expiration_date = d.pop("send_expiration_date", UNSET)

        send_field_2_pan = d.pop("send_field_2_pan", UNSET)

        send_track_data = d.pop("send_track_data", UNSET)

        transaction_timeout_threshold_seconds = d.pop("transaction_timeout_threshold_seconds", UNSET)

        transaction_token = d.pop("transaction_token", UNSET)

        transaction_options = cls(
            additional_data=additional_data,
            card_expiration_date_yymm=card_expiration_date_yymm,
            database_transaction_timeout=database_transaction_timeout,
            encryption_key_id=encryption_key_id,
            is_async=is_async,
            pre_auth_time_limit=pre_auth_time_limit,
            send_expiration_date=send_expiration_date,
            send_field_2_pan=send_field_2_pan,
            send_track_data=send_track_data,
            transaction_timeout_threshold_seconds=transaction_timeout_threshold_seconds,
            transaction_token=transaction_token,
        )

        transaction_options.additional_properties = d
        return transaction_options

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
