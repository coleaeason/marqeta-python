from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FundingAccountResponseModel")


@_attrs_define
class FundingAccountResponseModel:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        account_suffix (str | Unset):
        account_type (str | Unset):
        active (bool | Unset):  Default: False.
        business_token (str | Unset):
        date_sent_for_verification (datetime.datetime | Unset):
        date_verified (datetime.datetime | Unset):
        exp_date (str | Unset):
        is_default_account (bool | Unset):  Default: False.
        link_partner_account_reference_token (str | Unset):
        name_on_account (str | Unset):
        partner (str | Unset):
        token (str | Unset):
        type_ (str | Unset):
        user_token (str | Unset):
        verification_notes (str | Unset):
        verification_override (bool | Unset):  Default: False.
        verification_status (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    account_suffix: str | Unset = UNSET
    account_type: str | Unset = UNSET
    active: bool | Unset = False
    business_token: str | Unset = UNSET
    date_sent_for_verification: datetime.datetime | Unset = UNSET
    date_verified: datetime.datetime | Unset = UNSET
    exp_date: str | Unset = UNSET
    is_default_account: bool | Unset = False
    link_partner_account_reference_token: str | Unset = UNSET
    name_on_account: str | Unset = UNSET
    partner: str | Unset = UNSET
    token: str | Unset = UNSET
    type_: str | Unset = UNSET
    user_token: str | Unset = UNSET
    verification_notes: str | Unset = UNSET
    verification_override: bool | Unset = False
    verification_status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        account_suffix = self.account_suffix

        account_type = self.account_type

        active = self.active

        business_token = self.business_token

        date_sent_for_verification: str | Unset = UNSET
        if not isinstance(self.date_sent_for_verification, Unset):
            date_sent_for_verification = self.date_sent_for_verification.isoformat()

        date_verified: str | Unset = UNSET
        if not isinstance(self.date_verified, Unset):
            date_verified = self.date_verified.isoformat()

        exp_date = self.exp_date

        is_default_account = self.is_default_account

        link_partner_account_reference_token = self.link_partner_account_reference_token

        name_on_account = self.name_on_account

        partner = self.partner

        token = self.token

        type_ = self.type_

        user_token = self.user_token

        verification_notes = self.verification_notes

        verification_override = self.verification_override

        verification_status = self.verification_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if account_suffix is not UNSET:
            field_dict["account_suffix"] = account_suffix
        if account_type is not UNSET:
            field_dict["account_type"] = account_type
        if active is not UNSET:
            field_dict["active"] = active
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if date_sent_for_verification is not UNSET:
            field_dict["date_sent_for_verification"] = date_sent_for_verification
        if date_verified is not UNSET:
            field_dict["date_verified"] = date_verified
        if exp_date is not UNSET:
            field_dict["exp_date"] = exp_date
        if is_default_account is not UNSET:
            field_dict["is_default_account"] = is_default_account
        if link_partner_account_reference_token is not UNSET:
            field_dict["link_partner_account_reference_token"] = link_partner_account_reference_token
        if name_on_account is not UNSET:
            field_dict["name_on_account"] = name_on_account
        if partner is not UNSET:
            field_dict["partner"] = partner
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if verification_notes is not UNSET:
            field_dict["verification_notes"] = verification_notes
        if verification_override is not UNSET:
            field_dict["verification_override"] = verification_override
        if verification_status is not UNSET:
            field_dict["verification_status"] = verification_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        account_suffix = d.pop("account_suffix", UNSET)

        account_type = d.pop("account_type", UNSET)

        active = d.pop("active", UNSET)

        business_token = d.pop("business_token", UNSET)

        _date_sent_for_verification = d.pop("date_sent_for_verification", UNSET)
        date_sent_for_verification: datetime.datetime | Unset
        if isinstance(_date_sent_for_verification, Unset):
            date_sent_for_verification = UNSET
        else:
            date_sent_for_verification = datetime.datetime.fromisoformat(_date_sent_for_verification)

        _date_verified = d.pop("date_verified", UNSET)
        date_verified: datetime.datetime | Unset
        if isinstance(_date_verified, Unset):
            date_verified = UNSET
        else:
            date_verified = datetime.datetime.fromisoformat(_date_verified)

        exp_date = d.pop("exp_date", UNSET)

        is_default_account = d.pop("is_default_account", UNSET)

        link_partner_account_reference_token = d.pop("link_partner_account_reference_token", UNSET)

        name_on_account = d.pop("name_on_account", UNSET)

        partner = d.pop("partner", UNSET)

        token = d.pop("token", UNSET)

        type_ = d.pop("type", UNSET)

        user_token = d.pop("user_token", UNSET)

        verification_notes = d.pop("verification_notes", UNSET)

        verification_override = d.pop("verification_override", UNSET)

        verification_status = d.pop("verification_status", UNSET)

        funding_account_response_model = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            account_suffix=account_suffix,
            account_type=account_type,
            active=active,
            business_token=business_token,
            date_sent_for_verification=date_sent_for_verification,
            date_verified=date_verified,
            exp_date=exp_date,
            is_default_account=is_default_account,
            link_partner_account_reference_token=link_partner_account_reference_token,
            name_on_account=name_on_account,
            partner=partner,
            token=token,
            type_=type_,
            user_token=user_token,
            verification_notes=verification_notes,
            verification_override=verification_override,
            verification_status=verification_status,
        )

        funding_account_response_model.additional_properties = d
        return funding_account_response_model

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
