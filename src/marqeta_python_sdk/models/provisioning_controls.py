from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.in_app_provisioning import InAppProvisioning
    from ..models.manual_entry import ManualEntry
    from ..models.wallet_provider_card_on_file import WalletProviderCardOnFile
    from ..models.web_push_provisioning import WebPushProvisioning


T = TypeVar("T", bound="ProvisioningControls")


@_attrs_define
class ProvisioningControls:
    """
    Attributes:
        dwt_tar_avs_decline_on_address_number_mismatch (bool | Unset):
        dwt_tar_avs_decline_on_postal_code_mismatch (bool | Unset):
        dwt_use_card_status_during_auth (bool | Unset):
        dwt_verify_atc_during_auth (bool | Unset):
        enable_discretionary_data_during_tar (bool | Unset):
        force_yellow_path_for_card_product (bool | Unset): A value of `true` requires identity verification set-up for
            all digital wallets at the card product level.
        in_app_provisioning (InAppProvisioning | Unset):
        manual_entry (ManualEntry | Unset):
        wallet_provider_card_on_file (WalletProviderCardOnFile | Unset):
        web_push_provisioning (WebPushProvisioning | Unset):
    """

    dwt_tar_avs_decline_on_address_number_mismatch: bool | Unset = UNSET
    dwt_tar_avs_decline_on_postal_code_mismatch: bool | Unset = UNSET
    dwt_use_card_status_during_auth: bool | Unset = UNSET
    dwt_verify_atc_during_auth: bool | Unset = UNSET
    enable_discretionary_data_during_tar: bool | Unset = UNSET
    force_yellow_path_for_card_product: bool | Unset = UNSET
    in_app_provisioning: InAppProvisioning | Unset = UNSET
    manual_entry: ManualEntry | Unset = UNSET
    wallet_provider_card_on_file: WalletProviderCardOnFile | Unset = UNSET
    web_push_provisioning: WebPushProvisioning | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dwt_tar_avs_decline_on_address_number_mismatch = self.dwt_tar_avs_decline_on_address_number_mismatch

        dwt_tar_avs_decline_on_postal_code_mismatch = self.dwt_tar_avs_decline_on_postal_code_mismatch

        dwt_use_card_status_during_auth = self.dwt_use_card_status_during_auth

        dwt_verify_atc_during_auth = self.dwt_verify_atc_during_auth

        enable_discretionary_data_during_tar = self.enable_discretionary_data_during_tar

        force_yellow_path_for_card_product = self.force_yellow_path_for_card_product

        in_app_provisioning: dict[str, Any] | Unset = UNSET
        if not isinstance(self.in_app_provisioning, Unset):
            in_app_provisioning = self.in_app_provisioning.to_dict()

        manual_entry: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manual_entry, Unset):
            manual_entry = self.manual_entry.to_dict()

        wallet_provider_card_on_file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.wallet_provider_card_on_file, Unset):
            wallet_provider_card_on_file = self.wallet_provider_card_on_file.to_dict()

        web_push_provisioning: dict[str, Any] | Unset = UNSET
        if not isinstance(self.web_push_provisioning, Unset):
            web_push_provisioning = self.web_push_provisioning.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dwt_tar_avs_decline_on_address_number_mismatch is not UNSET:
            field_dict["dwt_tar_avs_decline_on_address_number_mismatch"] = (
                dwt_tar_avs_decline_on_address_number_mismatch
            )
        if dwt_tar_avs_decline_on_postal_code_mismatch is not UNSET:
            field_dict["dwt_tar_avs_decline_on_postal_code_mismatch"] = dwt_tar_avs_decline_on_postal_code_mismatch
        if dwt_use_card_status_during_auth is not UNSET:
            field_dict["dwt_use_card_status_during_auth"] = dwt_use_card_status_during_auth
        if dwt_verify_atc_during_auth is not UNSET:
            field_dict["dwt_verify_atc_during_auth"] = dwt_verify_atc_during_auth
        if enable_discretionary_data_during_tar is not UNSET:
            field_dict["enable_discretionary_data_during_tar"] = enable_discretionary_data_during_tar
        if force_yellow_path_for_card_product is not UNSET:
            field_dict["force_yellow_path_for_card_product"] = force_yellow_path_for_card_product
        if in_app_provisioning is not UNSET:
            field_dict["in_app_provisioning"] = in_app_provisioning
        if manual_entry is not UNSET:
            field_dict["manual_entry"] = manual_entry
        if wallet_provider_card_on_file is not UNSET:
            field_dict["wallet_provider_card_on_file"] = wallet_provider_card_on_file
        if web_push_provisioning is not UNSET:
            field_dict["web_push_provisioning"] = web_push_provisioning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.in_app_provisioning import InAppProvisioning
        from ..models.manual_entry import ManualEntry
        from ..models.wallet_provider_card_on_file import WalletProviderCardOnFile
        from ..models.web_push_provisioning import WebPushProvisioning

        d = dict(src_dict)
        dwt_tar_avs_decline_on_address_number_mismatch = d.pop("dwt_tar_avs_decline_on_address_number_mismatch", UNSET)

        dwt_tar_avs_decline_on_postal_code_mismatch = d.pop("dwt_tar_avs_decline_on_postal_code_mismatch", UNSET)

        dwt_use_card_status_during_auth = d.pop("dwt_use_card_status_during_auth", UNSET)

        dwt_verify_atc_during_auth = d.pop("dwt_verify_atc_during_auth", UNSET)

        enable_discretionary_data_during_tar = d.pop("enable_discretionary_data_during_tar", UNSET)

        force_yellow_path_for_card_product = d.pop("force_yellow_path_for_card_product", UNSET)

        _in_app_provisioning = d.pop("in_app_provisioning", UNSET)
        in_app_provisioning: InAppProvisioning | Unset
        if isinstance(_in_app_provisioning, Unset):
            in_app_provisioning = UNSET
        else:
            in_app_provisioning = InAppProvisioning.from_dict(_in_app_provisioning)

        _manual_entry = d.pop("manual_entry", UNSET)
        manual_entry: ManualEntry | Unset
        if isinstance(_manual_entry, Unset):
            manual_entry = UNSET
        else:
            manual_entry = ManualEntry.from_dict(_manual_entry)

        _wallet_provider_card_on_file = d.pop("wallet_provider_card_on_file", UNSET)
        wallet_provider_card_on_file: WalletProviderCardOnFile | Unset
        if isinstance(_wallet_provider_card_on_file, Unset):
            wallet_provider_card_on_file = UNSET
        else:
            wallet_provider_card_on_file = WalletProviderCardOnFile.from_dict(_wallet_provider_card_on_file)

        _web_push_provisioning = d.pop("web_push_provisioning", UNSET)
        web_push_provisioning: WebPushProvisioning | Unset
        if isinstance(_web_push_provisioning, Unset):
            web_push_provisioning = UNSET
        else:
            web_push_provisioning = WebPushProvisioning.from_dict(_web_push_provisioning)

        provisioning_controls = cls(
            dwt_tar_avs_decline_on_address_number_mismatch=dwt_tar_avs_decline_on_address_number_mismatch,
            dwt_tar_avs_decline_on_postal_code_mismatch=dwt_tar_avs_decline_on_postal_code_mismatch,
            dwt_use_card_status_during_auth=dwt_use_card_status_during_auth,
            dwt_verify_atc_during_auth=dwt_verify_atc_during_auth,
            enable_discretionary_data_during_tar=enable_discretionary_data_during_tar,
            force_yellow_path_for_card_product=force_yellow_path_for_card_product,
            in_app_provisioning=in_app_provisioning,
            manual_entry=manual_entry,
            wallet_provider_card_on_file=wallet_provider_card_on_file,
            web_push_provisioning=web_push_provisioning,
        )

        provisioning_controls.additional_properties = d
        return provisioning_controls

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
