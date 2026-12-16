from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_user_response_account_user_response_credit_accounts import (
        AccountUserResponseAccountUserResponseCreditAccounts,
    )


T = TypeVar("T", bound="AccountUserResponse")


@_attrs_define
class AccountUserResponse:
    """Object containing user information

    Attributes:
        address1 (str | Unset):
        address2 (str | Unset):
        city (str | Unset):
        country (str | Unset):
        credit_accounts (list[AccountUserResponseAccountUserResponseCreditAccounts] | Unset):
        email (str | Unset):
        first_name (str | Unset):
        last_name (str | Unset):
        phone (str | Unset):
        state (str | Unset):
        token (str | Unset):
        zip_ (str | Unset):
    """

    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    city: str | Unset = UNSET
    country: str | Unset = UNSET
    credit_accounts: list[AccountUserResponseAccountUserResponseCreditAccounts] | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    phone: str | Unset = UNSET
    state: str | Unset = UNSET
    token: str | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address1 = self.address1

        address2 = self.address2

        city = self.city

        country = self.country

        credit_accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credit_accounts, Unset):
            credit_accounts = []
            for credit_accounts_item_data in self.credit_accounts:
                credit_accounts_item = credit_accounts_item_data.to_dict()
                credit_accounts.append(credit_accounts_item)

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        phone = self.phone

        state = self.state

        token = self.token

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if city is not UNSET:
            field_dict["city"] = city
        if country is not UNSET:
            field_dict["country"] = country
        if credit_accounts is not UNSET:
            field_dict["credit_accounts"] = credit_accounts
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if state is not UNSET:
            field_dict["state"] = state
        if token is not UNSET:
            field_dict["token"] = token
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_user_response_account_user_response_credit_accounts import (
            AccountUserResponseAccountUserResponseCreditAccounts,
        )

        d = dict(src_dict)
        address1 = d.pop("address1", UNSET)

        address2 = d.pop("address2", UNSET)

        city = d.pop("city", UNSET)

        country = d.pop("country", UNSET)

        _credit_accounts = d.pop("credit_accounts", UNSET)
        credit_accounts: list[AccountUserResponseAccountUserResponseCreditAccounts] | Unset = UNSET
        if _credit_accounts is not UNSET:
            credit_accounts = []
            for credit_accounts_item_data in _credit_accounts:
                credit_accounts_item = AccountUserResponseAccountUserResponseCreditAccounts.from_dict(
                    credit_accounts_item_data
                )

                credit_accounts.append(credit_accounts_item)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        last_name = d.pop("last_name", UNSET)

        phone = d.pop("phone", UNSET)

        state = d.pop("state", UNSET)

        token = d.pop("token", UNSET)

        zip_ = d.pop("zip", UNSET)

        account_user_response = cls(
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            credit_accounts=credit_accounts,
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            state=state,
            token=token,
            zip_=zip_,
        )

        account_user_response.additional_properties = d
        return account_user_response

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
