from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_holder_group_config_kyc_required import AccountHolderGroupConfigKycRequired
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pre_kyc_controls import PreKycControls


T = TypeVar("T", bound="AccountHolderGroupConfig")


@_attrs_define
class AccountHolderGroupConfig:
    """
    Attributes:
        is_reloadable (bool | Unset):  Default: False.
        kyc_required (AccountHolderGroupConfigKycRequired | Unset):
        pre_kyc_controls (PreKycControls | Unset):
        real_time_fee_group_token (str | Unset):
    """

    is_reloadable: bool | Unset = False
    kyc_required: AccountHolderGroupConfigKycRequired | Unset = UNSET
    pre_kyc_controls: PreKycControls | Unset = UNSET
    real_time_fee_group_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_reloadable = self.is_reloadable

        kyc_required: str | Unset = UNSET
        if not isinstance(self.kyc_required, Unset):
            kyc_required = self.kyc_required.value

        pre_kyc_controls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pre_kyc_controls, Unset):
            pre_kyc_controls = self.pre_kyc_controls.to_dict()

        real_time_fee_group_token = self.real_time_fee_group_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_reloadable is not UNSET:
            field_dict["is_reloadable"] = is_reloadable
        if kyc_required is not UNSET:
            field_dict["kyc_required"] = kyc_required
        if pre_kyc_controls is not UNSET:
            field_dict["pre_kyc_controls"] = pre_kyc_controls
        if real_time_fee_group_token is not UNSET:
            field_dict["real_time_fee_group_token"] = real_time_fee_group_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pre_kyc_controls import PreKycControls

        d = dict(src_dict)
        is_reloadable = d.pop("is_reloadable", UNSET)

        _kyc_required = d.pop("kyc_required", UNSET)
        kyc_required: AccountHolderGroupConfigKycRequired | Unset
        if isinstance(_kyc_required, Unset):
            kyc_required = UNSET
        else:
            kyc_required = AccountHolderGroupConfigKycRequired(_kyc_required)

        _pre_kyc_controls = d.pop("pre_kyc_controls", UNSET)
        pre_kyc_controls: PreKycControls | Unset
        if isinstance(_pre_kyc_controls, Unset):
            pre_kyc_controls = UNSET
        else:
            pre_kyc_controls = PreKycControls.from_dict(_pre_kyc_controls)

        real_time_fee_group_token = d.pop("real_time_fee_group_token", UNSET)

        account_holder_group_config = cls(
            is_reloadable=is_reloadable,
            kyc_required=kyc_required,
            pre_kyc_controls=pre_kyc_controls,
            real_time_fee_group_token=real_time_fee_group_token,
        )

        account_holder_group_config.additional_properties = d
        return account_holder_group_config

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
