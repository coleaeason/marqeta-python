from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StrongCustomerAuthenticationLimits")


@_attrs_define
class StrongCustomerAuthenticationLimits:
    """
    Attributes:
        cavv_authentication_amount_incremental_percentage (str | Unset):
        enable_biometric_bypass_sca_contactless (bool | Unset):
        enable_cavv_authentication_amount_validation (bool | Unset):
        enable_issuer_tra_exemption (bool | Unset):
        sca_contactless_cumulative_amount_limit (float | Unset):
        sca_contactless_transaction_limit (float | Unset):
        sca_contactless_transactions_count_limit (int | Unset):
        sca_contactless_transactions_currency (str | Unset):
        sca_lvp_cumulative_amount_limit (float | Unset):
        sca_lvp_transaction_limit (float | Unset):
        sca_lvp_transactions_count_limit (int | Unset):
        sca_lvp_transactions_currency (str | Unset):
        sca_tra_exemption_amount_limit (float | Unset):
    """

    cavv_authentication_amount_incremental_percentage: str | Unset = UNSET
    enable_biometric_bypass_sca_contactless: bool | Unset = UNSET
    enable_cavv_authentication_amount_validation: bool | Unset = UNSET
    enable_issuer_tra_exemption: bool | Unset = UNSET
    sca_contactless_cumulative_amount_limit: float | Unset = UNSET
    sca_contactless_transaction_limit: float | Unset = UNSET
    sca_contactless_transactions_count_limit: int | Unset = UNSET
    sca_contactless_transactions_currency: str | Unset = UNSET
    sca_lvp_cumulative_amount_limit: float | Unset = UNSET
    sca_lvp_transaction_limit: float | Unset = UNSET
    sca_lvp_transactions_count_limit: int | Unset = UNSET
    sca_lvp_transactions_currency: str | Unset = UNSET
    sca_tra_exemption_amount_limit: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cavv_authentication_amount_incremental_percentage = self.cavv_authentication_amount_incremental_percentage

        enable_biometric_bypass_sca_contactless = self.enable_biometric_bypass_sca_contactless

        enable_cavv_authentication_amount_validation = self.enable_cavv_authentication_amount_validation

        enable_issuer_tra_exemption = self.enable_issuer_tra_exemption

        sca_contactless_cumulative_amount_limit = self.sca_contactless_cumulative_amount_limit

        sca_contactless_transaction_limit = self.sca_contactless_transaction_limit

        sca_contactless_transactions_count_limit = self.sca_contactless_transactions_count_limit

        sca_contactless_transactions_currency = self.sca_contactless_transactions_currency

        sca_lvp_cumulative_amount_limit = self.sca_lvp_cumulative_amount_limit

        sca_lvp_transaction_limit = self.sca_lvp_transaction_limit

        sca_lvp_transactions_count_limit = self.sca_lvp_transactions_count_limit

        sca_lvp_transactions_currency = self.sca_lvp_transactions_currency

        sca_tra_exemption_amount_limit = self.sca_tra_exemption_amount_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cavv_authentication_amount_incremental_percentage is not UNSET:
            field_dict["cavv_authentication_amount_incremental_percentage"] = (
                cavv_authentication_amount_incremental_percentage
            )
        if enable_biometric_bypass_sca_contactless is not UNSET:
            field_dict["enable_biometric_bypass_sca_contactless"] = enable_biometric_bypass_sca_contactless
        if enable_cavv_authentication_amount_validation is not UNSET:
            field_dict["enable_cavv_authentication_amount_validation"] = enable_cavv_authentication_amount_validation
        if enable_issuer_tra_exemption is not UNSET:
            field_dict["enable_issuer_tra_exemption"] = enable_issuer_tra_exemption
        if sca_contactless_cumulative_amount_limit is not UNSET:
            field_dict["sca_contactless_cumulative_amount_limit"] = sca_contactless_cumulative_amount_limit
        if sca_contactless_transaction_limit is not UNSET:
            field_dict["sca_contactless_transaction_limit"] = sca_contactless_transaction_limit
        if sca_contactless_transactions_count_limit is not UNSET:
            field_dict["sca_contactless_transactions_count_limit"] = sca_contactless_transactions_count_limit
        if sca_contactless_transactions_currency is not UNSET:
            field_dict["sca_contactless_transactions_currency"] = sca_contactless_transactions_currency
        if sca_lvp_cumulative_amount_limit is not UNSET:
            field_dict["sca_lvp_cumulative_amount_limit"] = sca_lvp_cumulative_amount_limit
        if sca_lvp_transaction_limit is not UNSET:
            field_dict["sca_lvp_transaction_limit"] = sca_lvp_transaction_limit
        if sca_lvp_transactions_count_limit is not UNSET:
            field_dict["sca_lvp_transactions_count_limit"] = sca_lvp_transactions_count_limit
        if sca_lvp_transactions_currency is not UNSET:
            field_dict["sca_lvp_transactions_currency"] = sca_lvp_transactions_currency
        if sca_tra_exemption_amount_limit is not UNSET:
            field_dict["sca_tra_exemption_amount_limit"] = sca_tra_exemption_amount_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cavv_authentication_amount_incremental_percentage = d.pop(
            "cavv_authentication_amount_incremental_percentage", UNSET
        )

        enable_biometric_bypass_sca_contactless = d.pop("enable_biometric_bypass_sca_contactless", UNSET)

        enable_cavv_authentication_amount_validation = d.pop("enable_cavv_authentication_amount_validation", UNSET)

        enable_issuer_tra_exemption = d.pop("enable_issuer_tra_exemption", UNSET)

        sca_contactless_cumulative_amount_limit = d.pop("sca_contactless_cumulative_amount_limit", UNSET)

        sca_contactless_transaction_limit = d.pop("sca_contactless_transaction_limit", UNSET)

        sca_contactless_transactions_count_limit = d.pop("sca_contactless_transactions_count_limit", UNSET)

        sca_contactless_transactions_currency = d.pop("sca_contactless_transactions_currency", UNSET)

        sca_lvp_cumulative_amount_limit = d.pop("sca_lvp_cumulative_amount_limit", UNSET)

        sca_lvp_transaction_limit = d.pop("sca_lvp_transaction_limit", UNSET)

        sca_lvp_transactions_count_limit = d.pop("sca_lvp_transactions_count_limit", UNSET)

        sca_lvp_transactions_currency = d.pop("sca_lvp_transactions_currency", UNSET)

        sca_tra_exemption_amount_limit = d.pop("sca_tra_exemption_amount_limit", UNSET)

        strong_customer_authentication_limits = cls(
            cavv_authentication_amount_incremental_percentage=cavv_authentication_amount_incremental_percentage,
            enable_biometric_bypass_sca_contactless=enable_biometric_bypass_sca_contactless,
            enable_cavv_authentication_amount_validation=enable_cavv_authentication_amount_validation,
            enable_issuer_tra_exemption=enable_issuer_tra_exemption,
            sca_contactless_cumulative_amount_limit=sca_contactless_cumulative_amount_limit,
            sca_contactless_transaction_limit=sca_contactless_transaction_limit,
            sca_contactless_transactions_count_limit=sca_contactless_transactions_count_limit,
            sca_contactless_transactions_currency=sca_contactless_transactions_currency,
            sca_lvp_cumulative_amount_limit=sca_lvp_cumulative_amount_limit,
            sca_lvp_transaction_limit=sca_lvp_transaction_limit,
            sca_lvp_transactions_count_limit=sca_lvp_transactions_count_limit,
            sca_lvp_transactions_currency=sca_lvp_transactions_currency,
            sca_tra_exemption_amount_limit=sca_tra_exemption_amount_limit,
        )

        strong_customer_authentication_limits.additional_properties = d
        return strong_customer_authentication_limits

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
