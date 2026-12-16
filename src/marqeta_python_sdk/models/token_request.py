from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenRequest")


@_attrs_define
class TokenRequest:
    """
    Attributes:
        account_number (str):
        cvv_number (str):
        exp_date (str):
        business_token (str | Unset): required if 'user_token' is null
        is_default_account (bool | Unset):  Default: False.
        postal_code (str | Unset):
        token (str | Unset):
        user_token (str | Unset): required if 'business_token' is null
        zip_ (str | Unset):
    """

    account_number: str
    cvv_number: str
    exp_date: str
    business_token: str | Unset = UNSET
    is_default_account: bool | Unset = False
    postal_code: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        cvv_number = self.cvv_number

        exp_date = self.exp_date

        business_token = self.business_token

        is_default_account = self.is_default_account

        postal_code = self.postal_code

        token = self.token

        user_token = self.user_token

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_number": account_number,
                "cvv_number": cvv_number,
                "exp_date": exp_date,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if is_default_account is not UNSET:
            field_dict["is_default_account"] = is_default_account
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_number = d.pop("account_number")

        cvv_number = d.pop("cvv_number")

        exp_date = d.pop("exp_date")

        business_token = d.pop("business_token", UNSET)

        is_default_account = d.pop("is_default_account", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        zip_ = d.pop("zip", UNSET)

        token_request = cls(
            account_number=account_number,
            cvv_number=cvv_number,
            exp_date=exp_date,
            business_token=business_token,
            is_default_account=is_default_account,
            postal_code=postal_code,
            token=token,
            user_token=user_token,
            zip_=zip_,
        )

        token_request.additional_properties = d
        return token_request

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
