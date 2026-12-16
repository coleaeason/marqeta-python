from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CardholderAuthenticationData")


@_attrs_define
class CardholderAuthenticationData:
    """Contains authentication data for 3D Secure and digital wallet token transactions:

    * `electronic_commerce_indicator` – The level of verification performed.
    * `verification_result` – The result of the verification.
    * `verification_value_created_by` – The transaction participant who determined the verification result.
    * `three_ds_message_version` – The 3D Secure message version used for authentication.
    * `authentication_method` – The 3D Secure authentication method.
    * `authentication_status` – The 3D Secure authentication status.
    * `acquirer_exemption` – Indicates a 3D Secure authentication exemption from the acquirer.
    * `issuer_exemption` – Indicates a 3D Secure authentication exemption from the issuer.
    * `cavv_authentication_amount` – CAVV authentication amount.
    * `raw_cavv_data` – Raw CAVV data provided by the card network.

        Attributes:
            acquirer_exemption (list[str] | Unset): Indicates 3D Secure authentication exemptions from the acquirer.
                This array is returned if it is included in the transaction data from the card network.
            authentication_method (str | Unset): Specifies the 3D Secure authentication method.
            authentication_status (str | Unset): Specifies the status of the 3D Secure authentication:

                * `ATTEMPTED`: Indicates that 3D Secure authentication was requested and processed by the card network.
                * `DATA_SHARE_EXEMPTED`: Indicates that 3D Secure authentication was for information only and exempted.
                * `EXEMPTED`: Indicates that 3D Secure authentication was requested but the challenge was exempted.
                * `EXEMPTION_CLAIMED`: Indicates that 3D Secure authentication was exempted because acquirer transaction risk
                analysis (TRA) was already performed.
                * `SCA_EXEMPTION`: Indicates that 3D Secure authentication was exempted because strong customer authentication
                (SCA) was already performed.
                * `SUCCESSFUL`: Indicates that 3D Secure authentication was successful.
                * `SUCCESSFUL_NON_PAYMENT`: Indicates that 3D Secure non-payment authentication was successful.
                * `THREEDS_REQUESTER_DATA_SHARE_EXEMPTION`: Status is deprecated and will be removed from a future release of
                the Marqeta platform.
                After June 2023, use `DATA_SHARE_EXEMPTION` instead.
                * `THREEDS_REQUESTER_SCA_EXEMPTION`: Status is deprecated and will be removed in a June 2023 release of the
                Marqeta platform.
                After June 2023, use `SCA_EXEMPTION` instead.
                * `THREEDS_REQUESTER_TRA_EXEMPTION`: Status is deprecated and will be removed in a June 2023 release of the
                Marqeta platform.
                After June 2023, use `EXEMPTION_CLAIMED` instead.
                * `UNAVAILABLE`:
                ** For Visa transactions, this status indicates that 3D Secure authentication was requested, but Marqeta's
                access control server (ACS) was not available.
                ** For Mastercard transactions, this status indicates that 3D Secure authentication was not available.
            cavv_authentication_amount (str | Unset): Authentication amount from the cardholder authentication verification
                value (CAVV) used to validate an authorization.
                This field is returned if it is included in the transaction data from the card network.

                To enable this field, contact your Marqeta representative.
            electronic_commerce_indicator (str | Unset): Status of the 3D Secure or digital wallet token transaction
                authentication attempt, as provided by a transaction participant.

                * `authentication_attempted`: Merchant attempted to authenticate, but either the issuer or the cardholder does
                not participate in 3D Secure or card tokenization.
                * `authentication_successful`: Cardholder authentication successful.
                * `no_authentication`: Non-authenticated e-commerce transaction.
            issuer_exemption (str | Unset): Indicates a 3D Secure authentication exemption from the issuer.
                This field is returned if it is included in the transaction data from the card network.
            raw_cavv_data (str | Unset): Raw cardholder authentication verification value provided by the card network.
                This field is returned if it is included in the transaction data from the card network.

                To enable this field, contact your Marqeta representative.
            three_ds_data_quality (str | Unset):
            three_ds_message_version (str | Unset): Specifies the 3D Secure message version used for authentication.
            three_ds_reference_id (str | Unset): The 3D Secure authentication indicator, as provided by the Mastercard card
                network.
            verification_result (str | Unset): Result of cardholder authentication verification value (CAVV) or
                accountholder authentication value (AAV) verification performed by the card network.

                * `failed`
                * `not_present`
                * `not_provided`
                * `not_verified`
                * `not_verified_authentication_outage`
                * `verified`
                * `verified_amount_checked`
                * `verified_amount_greater_than_20_percent`: For Mastercard AAV verification, indicates that the original
                authentication amount and final authorization amount are mismatched, and that the final authorization amount
                exceeds the original authentication amount by more than 20%.
                This 20% margin falls outside Mastercard's suggested tolerance for what a European cardholder might reasonably
                expect when the total transaction amount is not known in advance.
                * `verified_amount_less_than_20_percent`: For Mastercard AAV verification, indicates that the original
                authentication amount and final authorization amount are mismatched, and that the final authorization amount
                exceeds the original authentication amount by 20% or less.
                This 20% margin falls within Mastercard's suggested tolerance for what a European cardholder might reasonably
                expect when the total transaction amount is not known in advance.
                * `not_verified_mac_key_validation_passed`: For Mastercard only.
                This field is present when the transaction passes MAC key validation but Dynamic Linking was not performed by
                the Mastercard card network due to system connectivity issues.
                * `not_verified_mac_key_validation_failed`: For Mastercard only.
                This field is present when the transaction fails MAC key validation and Dynamic Linking was not performed by the
                Mastercard card network due to system connectivity issues.
            verification_value_created_by (str | Unset): Transaction participant who determined the verification result.
    """

    acquirer_exemption: list[str] | Unset = UNSET
    authentication_method: str | Unset = UNSET
    authentication_status: str | Unset = UNSET
    cavv_authentication_amount: str | Unset = UNSET
    electronic_commerce_indicator: str | Unset = UNSET
    issuer_exemption: str | Unset = UNSET
    raw_cavv_data: str | Unset = UNSET
    three_ds_data_quality: str | Unset = UNSET
    three_ds_message_version: str | Unset = UNSET
    three_ds_reference_id: str | Unset = UNSET
    verification_result: str | Unset = UNSET
    verification_value_created_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        acquirer_exemption: list[str] | Unset = UNSET
        if not isinstance(self.acquirer_exemption, Unset):
            acquirer_exemption = self.acquirer_exemption

        authentication_method = self.authentication_method

        authentication_status = self.authentication_status

        cavv_authentication_amount = self.cavv_authentication_amount

        electronic_commerce_indicator = self.electronic_commerce_indicator

        issuer_exemption = self.issuer_exemption

        raw_cavv_data = self.raw_cavv_data

        three_ds_data_quality = self.three_ds_data_quality

        three_ds_message_version = self.three_ds_message_version

        three_ds_reference_id = self.three_ds_reference_id

        verification_result = self.verification_result

        verification_value_created_by = self.verification_value_created_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if acquirer_exemption is not UNSET:
            field_dict["acquirer_exemption"] = acquirer_exemption
        if authentication_method is not UNSET:
            field_dict["authentication_method"] = authentication_method
        if authentication_status is not UNSET:
            field_dict["authentication_status"] = authentication_status
        if cavv_authentication_amount is not UNSET:
            field_dict["cavv_authentication_amount"] = cavv_authentication_amount
        if electronic_commerce_indicator is not UNSET:
            field_dict["electronic_commerce_indicator"] = electronic_commerce_indicator
        if issuer_exemption is not UNSET:
            field_dict["issuer_exemption"] = issuer_exemption
        if raw_cavv_data is not UNSET:
            field_dict["raw_cavv_data"] = raw_cavv_data
        if three_ds_data_quality is not UNSET:
            field_dict["three_ds_data_quality"] = three_ds_data_quality
        if three_ds_message_version is not UNSET:
            field_dict["three_ds_message_version"] = three_ds_message_version
        if three_ds_reference_id is not UNSET:
            field_dict["three_ds_reference_id"] = three_ds_reference_id
        if verification_result is not UNSET:
            field_dict["verification_result"] = verification_result
        if verification_value_created_by is not UNSET:
            field_dict["verification_value_created_by"] = verification_value_created_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        acquirer_exemption = cast(list[str], d.pop("acquirer_exemption", UNSET))

        authentication_method = d.pop("authentication_method", UNSET)

        authentication_status = d.pop("authentication_status", UNSET)

        cavv_authentication_amount = d.pop("cavv_authentication_amount", UNSET)

        electronic_commerce_indicator = d.pop("electronic_commerce_indicator", UNSET)

        issuer_exemption = d.pop("issuer_exemption", UNSET)

        raw_cavv_data = d.pop("raw_cavv_data", UNSET)

        three_ds_data_quality = d.pop("three_ds_data_quality", UNSET)

        three_ds_message_version = d.pop("three_ds_message_version", UNSET)

        three_ds_reference_id = d.pop("three_ds_reference_id", UNSET)

        verification_result = d.pop("verification_result", UNSET)

        verification_value_created_by = d.pop("verification_value_created_by", UNSET)

        cardholder_authentication_data = cls(
            acquirer_exemption=acquirer_exemption,
            authentication_method=authentication_method,
            authentication_status=authentication_status,
            cavv_authentication_amount=cavv_authentication_amount,
            electronic_commerce_indicator=electronic_commerce_indicator,
            issuer_exemption=issuer_exemption,
            raw_cavv_data=raw_cavv_data,
            three_ds_data_quality=three_ds_data_quality,
            three_ds_message_version=three_ds_message_version,
            three_ds_reference_id=three_ds_reference_id,
            verification_result=verification_result,
            verification_value_created_by=verification_value_created_by,
        )

        cardholder_authentication_data.additional_properties = d
        return cardholder_authentication_data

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
