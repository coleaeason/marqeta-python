from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ach_partner_request_model_partner import AchPartnerRequestModelPartner
from ..types import UNSET, Unset

T = TypeVar("T", bound="AchPartnerRequestModel")


@_attrs_define
class AchPartnerRequestModel:
    """
    Attributes:
        partner (AchPartnerRequestModelPartner):
        partner_account_link_reference_token (str):
        business_token (str | Unset): Required if 'user_token' is null
        idempotent_hash (str | Unset):
        is_default_account (bool | Unset):  Default: False.
        token (str | Unset):
        user_token (str | Unset): Required if 'business_token' is null
    """

    partner: AchPartnerRequestModelPartner
    partner_account_link_reference_token: str
    business_token: str | Unset = UNSET
    idempotent_hash: str | Unset = UNSET
    is_default_account: bool | Unset = False
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        partner = self.partner.value

        partner_account_link_reference_token = self.partner_account_link_reference_token

        business_token = self.business_token

        idempotent_hash = self.idempotent_hash

        is_default_account = self.is_default_account

        token = self.token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "partner": partner,
                "partner_account_link_reference_token": partner_account_link_reference_token,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if idempotent_hash is not UNSET:
            field_dict["idempotentHash"] = idempotent_hash
        if is_default_account is not UNSET:
            field_dict["is_default_account"] = is_default_account
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        partner = AchPartnerRequestModelPartner(d.pop("partner"))

        partner_account_link_reference_token = d.pop("partner_account_link_reference_token")

        business_token = d.pop("business_token", UNSET)

        idempotent_hash = d.pop("idempotentHash", UNSET)

        is_default_account = d.pop("is_default_account", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        ach_partner_request_model = cls(
            partner=partner,
            partner_account_link_reference_token=partner_account_link_reference_token,
            business_token=business_token,
            idempotent_hash=idempotent_hash,
            is_default_account=is_default_account,
            token=token,
            user_token=user_token,
        )

        ach_partner_request_model.additional_properties = d
        return ach_partner_request_model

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
