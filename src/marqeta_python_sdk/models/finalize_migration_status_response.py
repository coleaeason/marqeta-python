from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.finalize_migration_status_response_status import FinalizeMigrationStatusResponseStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="FinalizeMigrationStatusResponse")


@_attrs_define
class FinalizeMigrationStatusResponse:
    """Finalize status of a migrated account.

    Attributes:
        account_token (str | Unset): Unique identifier of the credit account with associated finalize response.
        available_credit_adjustment (float | Unset): the amount of the available credit adjustment created.
        created_time (datetime.datetime | Unset): Date and time when the finalize status was created, in UTC.
        current_balance_adjustment (float | Unset): the amount of the curent balance adjustment created.
        expected_available_credit (float | Unset): the latest balance of the account from the migrated program
        expected_current_balance (float | Unset): the latest balance of the account from the migrated program
        final_available_credit (float | Unset): the latest balance of the account from the migrated program
        final_current_balance (float | Unset): the latest balance of the account from the migrated program
        status (FinalizeMigrationStatusResponseStatus | Unset): Finalize status of the account.
        token (str | Unset): Unique identifier of the finalize entry.
        updated_time (datetime.datetime | Unset): Date and time when the finalize status was updated, in UTC.
        user_token (str | Unset): Unique user token tied to the credit account.
    """

    account_token: str | Unset = UNSET
    available_credit_adjustment: float | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    current_balance_adjustment: float | Unset = UNSET
    expected_available_credit: float | Unset = UNSET
    expected_current_balance: float | Unset = UNSET
    final_available_credit: float | Unset = UNSET
    final_current_balance: float | Unset = UNSET
    status: FinalizeMigrationStatusResponseStatus | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        available_credit_adjustment = self.available_credit_adjustment

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        current_balance_adjustment = self.current_balance_adjustment

        expected_available_credit = self.expected_available_credit

        expected_current_balance = self.expected_current_balance

        final_available_credit = self.final_available_credit

        final_current_balance = self.final_current_balance

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if available_credit_adjustment is not UNSET:
            field_dict["available_credit_adjustment"] = available_credit_adjustment
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if current_balance_adjustment is not UNSET:
            field_dict["current_balance_adjustment"] = current_balance_adjustment
        if expected_available_credit is not UNSET:
            field_dict["expected_available_credit"] = expected_available_credit
        if expected_current_balance is not UNSET:
            field_dict["expected_current_balance"] = expected_current_balance
        if final_available_credit is not UNSET:
            field_dict["final_available_credit"] = final_available_credit
        if final_current_balance is not UNSET:
            field_dict["final_current_balance"] = final_current_balance
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token", UNSET)

        available_credit_adjustment = d.pop("available_credit_adjustment", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        current_balance_adjustment = d.pop("current_balance_adjustment", UNSET)

        expected_available_credit = d.pop("expected_available_credit", UNSET)

        expected_current_balance = d.pop("expected_current_balance", UNSET)

        final_available_credit = d.pop("final_available_credit", UNSET)

        final_current_balance = d.pop("final_current_balance", UNSET)

        _status = d.pop("status", UNSET)
        status: FinalizeMigrationStatusResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = FinalizeMigrationStatusResponseStatus(_status)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        user_token = d.pop("user_token", UNSET)

        finalize_migration_status_response = cls(
            account_token=account_token,
            available_credit_adjustment=available_credit_adjustment,
            created_time=created_time,
            current_balance_adjustment=current_balance_adjustment,
            expected_available_credit=expected_available_credit,
            expected_current_balance=expected_current_balance,
            final_available_credit=final_available_credit,
            final_current_balance=final_current_balance,
            status=status,
            token=token,
            updated_time=updated_time,
            user_token=user_token,
        )

        finalize_migration_status_response.additional_properties = d
        return finalize_migration_status_response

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
