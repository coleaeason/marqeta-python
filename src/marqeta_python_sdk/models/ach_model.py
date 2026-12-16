from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ach_model_account_type import AchModelAccountType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AchModel")


@_attrs_define
class AchModel:
    """
    Attributes:
        account_number (str):
        account_type (AchModelAccountType):
        name_on_account (str):
        routing_number (str):
        bank_name (str | Unset):
        business_token (str | Unset): Required if 'user_token' is null
        is_default_account (bool | Unset):  Default: False.
        token (str | Unset):
        user_token (str | Unset): Required if 'business_token' is null
        verification_notes (str | Unset):
        verification_override (bool | Unset):  Default: False.
    """

    account_number: str
    account_type: AchModelAccountType
    name_on_account: str
    routing_number: str
    bank_name: str | Unset = UNSET
    business_token: str | Unset = UNSET
    is_default_account: bool | Unset = False
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    verification_notes: str | Unset = UNSET
    verification_override: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        account_type = self.account_type.value

        name_on_account = self.name_on_account

        routing_number = self.routing_number

        bank_name = self.bank_name

        business_token = self.business_token

        is_default_account = self.is_default_account

        token = self.token

        user_token = self.user_token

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
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if is_default_account is not UNSET:
            field_dict["is_default_account"] = is_default_account
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if verification_notes is not UNSET:
            field_dict["verification_notes"] = verification_notes
        if verification_override is not UNSET:
            field_dict["verification_override"] = verification_override

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_number = d.pop("account_number")

        account_type = AchModelAccountType(d.pop("account_type"))

        name_on_account = d.pop("name_on_account")

        routing_number = d.pop("routing_number")

        bank_name = d.pop("bank_name", UNSET)

        business_token = d.pop("business_token", UNSET)

        is_default_account = d.pop("is_default_account", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        verification_notes = d.pop("verification_notes", UNSET)

        verification_override = d.pop("verification_override", UNSET)

        ach_model = cls(
            account_number=account_number,
            account_type=account_type,
            name_on_account=name_on_account,
            routing_number=routing_number,
            bank_name=bank_name,
            business_token=business_token,
            is_default_account=is_default_account,
            token=token,
            user_token=user_token,
            verification_notes=verification_notes,
            verification_override=verification_override,
        )

        ach_model.additional_properties = d
        return ach_model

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
