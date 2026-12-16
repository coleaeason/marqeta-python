from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenServiceProvider")


@_attrs_define
class TokenServiceProvider:
    """Contains information held and provided by the token service provider (card network).

    Attributes:
        pan_reference_id (str): Unique identifier of the digital wallet token primary account number (PAN) within the
            card network.
        correlation_id (str | Unset): For Mastercard only.
            Unique value representing a tokenization request.
        token_assurance_level (str | Unset): For Mastercard only.
            Represents the confidence level in the digital wallet token.
        token_eligibility_decision (str | Unset): Digital wallet's decision as to whether the digital wallet token
            should be provisioned.
        token_expiration (str | Unset): Expiration date of the digital wallet token.
        token_pan (str | Unset): Primary account number (PAN) of the digital wallet token.
        token_reference_id (str | Unset): Unique identifier of the digital wallet token within the card network.
        token_requestor_id (str | Unset): Unique numerical identifier of the token requestor within the card network.
            These ID numbers map to `token_requestor_name` field values as follows:

            *Mastercard*

            * 50110030273 – `APPLE_PAY`
            * 50120834693 – `ANDROID_PAY`
            * 50139059239 – `SAMSUNG_PAY`

            *Visa*

            * 40010030273 – `APPLE_PAY`
            * 40010075001 – `ANDROID_PAY`
            * 40010043095 – `SAMSUNG_PAY`
            * 40010075196 – `MICROSOFT_PAY`
            * 40010075338 – `VISA_CHECKOUT`
            * 40010075449 – `FACEBOOK`
            * 40010075839 – `NETFLIX`
            * 40010077056 – `FITBIT_PAY`
            * 40010069887 – `GARMIN_PAY`
        token_requestor_name (str | Unset): Name of the token requestor within the card network.

            *NOTE:* The list of example values for this field is maintained by the card networks and is subject to change.
        token_score (str | Unset): Token score assigned by the digital wallet.
        token_service_provider_id (str | Unset):
        token_type (str | Unset): Type of the digital wallet token.
    """

    pan_reference_id: str
    correlation_id: str | Unset = UNSET
    token_assurance_level: str | Unset = UNSET
    token_eligibility_decision: str | Unset = UNSET
    token_expiration: str | Unset = UNSET
    token_pan: str | Unset = UNSET
    token_reference_id: str | Unset = UNSET
    token_requestor_id: str | Unset = UNSET
    token_requestor_name: str | Unset = UNSET
    token_score: str | Unset = UNSET
    token_service_provider_id: str | Unset = UNSET
    token_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pan_reference_id = self.pan_reference_id

        correlation_id = self.correlation_id

        token_assurance_level = self.token_assurance_level

        token_eligibility_decision = self.token_eligibility_decision

        token_expiration = self.token_expiration

        token_pan = self.token_pan

        token_reference_id = self.token_reference_id

        token_requestor_id = self.token_requestor_id

        token_requestor_name = self.token_requestor_name

        token_score = self.token_score

        token_service_provider_id = self.token_service_provider_id

        token_type = self.token_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pan_reference_id": pan_reference_id,
            }
        )
        if correlation_id is not UNSET:
            field_dict["correlation_id"] = correlation_id
        if token_assurance_level is not UNSET:
            field_dict["token_assurance_level"] = token_assurance_level
        if token_eligibility_decision is not UNSET:
            field_dict["token_eligibility_decision"] = token_eligibility_decision
        if token_expiration is not UNSET:
            field_dict["token_expiration"] = token_expiration
        if token_pan is not UNSET:
            field_dict["token_pan"] = token_pan
        if token_reference_id is not UNSET:
            field_dict["token_reference_id"] = token_reference_id
        if token_requestor_id is not UNSET:
            field_dict["token_requestor_id"] = token_requestor_id
        if token_requestor_name is not UNSET:
            field_dict["token_requestor_name"] = token_requestor_name
        if token_score is not UNSET:
            field_dict["token_score"] = token_score
        if token_service_provider_id is not UNSET:
            field_dict["token_service_provider_id"] = token_service_provider_id
        if token_type is not UNSET:
            field_dict["token_type"] = token_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pan_reference_id = d.pop("pan_reference_id")

        correlation_id = d.pop("correlation_id", UNSET)

        token_assurance_level = d.pop("token_assurance_level", UNSET)

        token_eligibility_decision = d.pop("token_eligibility_decision", UNSET)

        token_expiration = d.pop("token_expiration", UNSET)

        token_pan = d.pop("token_pan", UNSET)

        token_reference_id = d.pop("token_reference_id", UNSET)

        token_requestor_id = d.pop("token_requestor_id", UNSET)

        token_requestor_name = d.pop("token_requestor_name", UNSET)

        token_score = d.pop("token_score", UNSET)

        token_service_provider_id = d.pop("token_service_provider_id", UNSET)

        token_type = d.pop("token_type", UNSET)

        token_service_provider = cls(
            pan_reference_id=pan_reference_id,
            correlation_id=correlation_id,
            token_assurance_level=token_assurance_level,
            token_eligibility_decision=token_eligibility_decision,
            token_expiration=token_expiration,
            token_pan=token_pan,
            token_reference_id=token_reference_id,
            token_requestor_id=token_requestor_id,
            token_requestor_name=token_requestor_name,
            token_score=token_score,
            token_service_provider_id=token_service_provider_id,
            token_type=token_type,
        )

        token_service_provider.additional_properties = d
        return token_service_provider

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
