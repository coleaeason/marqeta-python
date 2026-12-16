from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.base_ach_request_model_account_type import BaseAchRequestModelAccountType
from ..types import UNSET, Unset

T = TypeVar("T", bound="BaseAchRequestModel")


@_attrs_define
class BaseAchRequestModel:
    """
    Attributes:
        account_number (str):
        account_type (BaseAchRequestModelAccountType):
        name_on_account (str):
        routing_number (str):
        bank_name (str | Unset):
        is_default_account (bool | Unset):  Default: False.
        token (str | Unset):
        verification_notes (str | Unset):
        verification_override (bool | Unset):  Default: False.
    """

    account_number: str
    account_type: BaseAchRequestModelAccountType
    name_on_account: str
    routing_number: str
    bank_name: str | Unset = UNSET
    is_default_account: bool | Unset = False
    token: str | Unset = UNSET
    verification_notes: str | Unset = UNSET
    verification_override: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        account_type = self.account_type.value

        name_on_account = self.name_on_account

        routing_number = self.routing_number

        bank_name = self.bank_name

        is_default_account = self.is_default_account

        token = self.token

        verification_notes = self.verification_notes

        verification_override = self.verification_override

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_number": account_number,
                "account_type": account_type,
                "name_on_account": name_on_account,
                "routing_number": routing_number,
            }
        )
        if bank_name is not UNSET:
            field_dict["bank_name"] = bank_name
        if is_default_account is not UNSET:
            field_dict["is_default_account"] = is_default_account
        if token is not UNSET:
            field_dict["token"] = token
        if verification_notes is not UNSET:
            field_dict["verification_notes"] = verification_notes
        if verification_override is not UNSET:
            field_dict["verification_override"] = verification_override

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_number = d.pop("account_number")

        account_type = BaseAchRequestModelAccountType(d.pop("account_type"))

        name_on_account = d.pop("name_on_account")

        routing_number = d.pop("routing_number")

        bank_name = d.pop("bank_name", UNSET)

        is_default_account = d.pop("is_default_account", UNSET)

        token = d.pop("token", UNSET)

        verification_notes = d.pop("verification_notes", UNSET)

        verification_override = d.pop("verification_override", UNSET)

        base_ach_request_model = cls(
            account_number=account_number,
            account_type=account_type,
            name_on_account=name_on_account,
            routing_number=routing_number,
            bank_name=bank_name,
            is_default_account=is_default_account,
            token=token,
            verification_notes=verification_notes,
            verification_override=verification_override,
        )

        base_ach_request_model.additional_properties = d
        return base_ach_request_model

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
