from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avs_controls import AvsControls
    from ..models.strong_customer_authentication_limits import StrongCustomerAuthenticationLimits


T = TypeVar("T", bound="TransactionControls")


@_attrs_define
class TransactionControls:
    """
    Attributes:
        accepted_countries_token (str | Unset): 50 char max (default = accept_us_only)
        address_verification (AvsControls | Unset):
        allow_chip_fallback (bool | Unset):  Default: False.
        allow_first_pin_set_via_financial_transaction (bool | Unset):  Default: False.
        allow_gpa_auth (bool | Unset):  Default: False.
        allow_mcc_group_authorization_controls (bool | Unset):  Default: False.
        allow_network_load (bool | Unset):  Default: False.
        allow_network_load_card_activation (bool | Unset):  Default: False.
        allow_quasi_cash (bool | Unset):  Default: False.
        always_require_icc (bool | Unset):  Default: False.
        always_require_pin (bool | Unset):  Default: False.
        enable_cardholder_verification_biometric_in_payload (bool | Unset):  Default: False.
        enable_credit_service (bool | Unset):  Default: False.
        enable_partial_auth_approval (bool | Unset):  Default: False.
        ignore_card_suspended_state (bool | Unset):  Default: False.
        notification_language (str | Unset):
        quasi_cash_exempt_merchant_group_token (str | Unset): 36 char max
        quasi_cash_exempt_mids (str | Unset):
        require_card_not_present_card_security_code (bool | Unset):  Default: False.
        strong_customer_authentication_limits (StrongCustomerAuthenticationLimits | Unset):
    """

    accepted_countries_token: str | Unset = UNSET
    address_verification: AvsControls | Unset = UNSET
    allow_chip_fallback: bool | Unset = False
    allow_first_pin_set_via_financial_transaction: bool | Unset = False
    allow_gpa_auth: bool | Unset = False
    allow_mcc_group_authorization_controls: bool | Unset = False
    allow_network_load: bool | Unset = False
    allow_network_load_card_activation: bool | Unset = False
    allow_quasi_cash: bool | Unset = False
    always_require_icc: bool | Unset = False
    always_require_pin: bool | Unset = False
    enable_cardholder_verification_biometric_in_payload: bool | Unset = False
    enable_credit_service: bool | Unset = False
    enable_partial_auth_approval: bool | Unset = False
    ignore_card_suspended_state: bool | Unset = False
    notification_language: str | Unset = UNSET
    quasi_cash_exempt_merchant_group_token: str | Unset = UNSET
    quasi_cash_exempt_mids: str | Unset = UNSET
    require_card_not_present_card_security_code: bool | Unset = False
    strong_customer_authentication_limits: StrongCustomerAuthenticationLimits | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepted_countries_token = self.accepted_countries_token

        address_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_verification, Unset):
            address_verification = self.address_verification.to_dict()

        allow_chip_fallback = self.allow_chip_fallback

        allow_first_pin_set_via_financial_transaction = self.allow_first_pin_set_via_financial_transaction

        allow_gpa_auth = self.allow_gpa_auth

        allow_mcc_group_authorization_controls = self.allow_mcc_group_authorization_controls

        allow_network_load = self.allow_network_load

        allow_network_load_card_activation = self.allow_network_load_card_activation

        allow_quasi_cash = self.allow_quasi_cash

        always_require_icc = self.always_require_icc

        always_require_pin = self.always_require_pin

        enable_cardholder_verification_biometric_in_payload = self.enable_cardholder_verification_biometric_in_payload

        enable_credit_service = self.enable_credit_service

        enable_partial_auth_approval = self.enable_partial_auth_approval

        ignore_card_suspended_state = self.ignore_card_suspended_state

        notification_language = self.notification_language

        quasi_cash_exempt_merchant_group_token = self.quasi_cash_exempt_merchant_group_token

        quasi_cash_exempt_mids = self.quasi_cash_exempt_mids

        require_card_not_present_card_security_code = self.require_card_not_present_card_security_code

        strong_customer_authentication_limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.strong_customer_authentication_limits, Unset):
            strong_customer_authentication_limits = self.strong_customer_authentication_limits.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accepted_countries_token is not UNSET:
            field_dict["accepted_countries_token"] = accepted_countries_token
        if address_verification is not UNSET:
            field_dict["address_verification"] = address_verification
        if allow_chip_fallback is not UNSET:
            field_dict["allow_chip_fallback"] = allow_chip_fallback
        if allow_first_pin_set_via_financial_transaction is not UNSET:
            field_dict["allow_first_pin_set_via_financial_transaction"] = allow_first_pin_set_via_financial_transaction
        if allow_gpa_auth is not UNSET:
            field_dict["allow_gpa_auth"] = allow_gpa_auth
        if allow_mcc_group_authorization_controls is not UNSET:
            field_dict["allow_mcc_group_authorization_controls"] = allow_mcc_group_authorization_controls
        if allow_network_load is not UNSET:
            field_dict["allow_network_load"] = allow_network_load
        if allow_network_load_card_activation is not UNSET:
            field_dict["allow_network_load_card_activation"] = allow_network_load_card_activation
        if allow_quasi_cash is not UNSET:
            field_dict["allow_quasi_cash"] = allow_quasi_cash
        if always_require_icc is not UNSET:
            field_dict["always_require_icc"] = always_require_icc
        if always_require_pin is not UNSET:
            field_dict["always_require_pin"] = always_require_pin
        if enable_cardholder_verification_biometric_in_payload is not UNSET:
            field_dict["enable_cardholder_verification_biometric_in_payload"] = (
                enable_cardholder_verification_biometric_in_payload
            )
        if enable_credit_service is not UNSET:
            field_dict["enable_credit_service"] = enable_credit_service
        if enable_partial_auth_approval is not UNSET:
            field_dict["enable_partial_auth_approval"] = enable_partial_auth_approval
        if ignore_card_suspended_state is not UNSET:
            field_dict["ignore_card_suspended_state"] = ignore_card_suspended_state
        if notification_language is not UNSET:
            field_dict["notification_language"] = notification_language
        if quasi_cash_exempt_merchant_group_token is not UNSET:
            field_dict["quasi_cash_exempt_merchant_group_token"] = quasi_cash_exempt_merchant_group_token
        if quasi_cash_exempt_mids is not UNSET:
            field_dict["quasi_cash_exempt_mids"] = quasi_cash_exempt_mids
        if require_card_not_present_card_security_code is not UNSET:
            field_dict["require_card_not_present_card_security_code"] = require_card_not_present_card_security_code
        if strong_customer_authentication_limits is not UNSET:
            field_dict["strong_customer_authentication_limits"] = strong_customer_authentication_limits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avs_controls import AvsControls
        from ..models.strong_customer_authentication_limits import StrongCustomerAuthenticationLimits

        d = dict(src_dict)
        accepted_countries_token = d.pop("accepted_countries_token", UNSET)

        _address_verification = d.pop("address_verification", UNSET)
        address_verification: AvsControls | Unset
        if isinstance(_address_verification, Unset):
            address_verification = UNSET
        else:
            address_verification = AvsControls.from_dict(_address_verification)

        allow_chip_fallback = d.pop("allow_chip_fallback", UNSET)

        allow_first_pin_set_via_financial_transaction = d.pop("allow_first_pin_set_via_financial_transaction", UNSET)

        allow_gpa_auth = d.pop("allow_gpa_auth", UNSET)

        allow_mcc_group_authorization_controls = d.pop("allow_mcc_group_authorization_controls", UNSET)

        allow_network_load = d.pop("allow_network_load", UNSET)

        allow_network_load_card_activation = d.pop("allow_network_load_card_activation", UNSET)

        allow_quasi_cash = d.pop("allow_quasi_cash", UNSET)

        always_require_icc = d.pop("always_require_icc", UNSET)

        always_require_pin = d.pop("always_require_pin", UNSET)

        enable_cardholder_verification_biometric_in_payload = d.pop(
            "enable_cardholder_verification_biometric_in_payload", UNSET
        )

        enable_credit_service = d.pop("enable_credit_service", UNSET)

        enable_partial_auth_approval = d.pop("enable_partial_auth_approval", UNSET)

        ignore_card_suspended_state = d.pop("ignore_card_suspended_state", UNSET)

        notification_language = d.pop("notification_language", UNSET)

        quasi_cash_exempt_merchant_group_token = d.pop("quasi_cash_exempt_merchant_group_token", UNSET)

        quasi_cash_exempt_mids = d.pop("quasi_cash_exempt_mids", UNSET)

        require_card_not_present_card_security_code = d.pop("require_card_not_present_card_security_code", UNSET)

        _strong_customer_authentication_limits = d.pop("strong_customer_authentication_limits", UNSET)
        strong_customer_authentication_limits: StrongCustomerAuthenticationLimits | Unset
        if isinstance(_strong_customer_authentication_limits, Unset):
            strong_customer_authentication_limits = UNSET
        else:
            strong_customer_authentication_limits = StrongCustomerAuthenticationLimits.from_dict(
                _strong_customer_authentication_limits
            )

        transaction_controls = cls(
            accepted_countries_token=accepted_countries_token,
            address_verification=address_verification,
            allow_chip_fallback=allow_chip_fallback,
            allow_first_pin_set_via_financial_transaction=allow_first_pin_set_via_financial_transaction,
            allow_gpa_auth=allow_gpa_auth,
            allow_mcc_group_authorization_controls=allow_mcc_group_authorization_controls,
            allow_network_load=allow_network_load,
            allow_network_load_card_activation=allow_network_load_card_activation,
            allow_quasi_cash=allow_quasi_cash,
            always_require_icc=always_require_icc,
            always_require_pin=always_require_pin,
            enable_cardholder_verification_biometric_in_payload=enable_cardholder_verification_biometric_in_payload,
            enable_credit_service=enable_credit_service,
            enable_partial_auth_approval=enable_partial_auth_approval,
            ignore_card_suspended_state=ignore_card_suspended_state,
            notification_language=notification_language,
            quasi_cash_exempt_merchant_group_token=quasi_cash_exempt_merchant_group_token,
            quasi_cash_exempt_mids=quasi_cash_exempt_mids,
            require_card_not_present_card_security_code=require_card_not_present_card_security_code,
            strong_customer_authentication_limits=strong_customer_authentication_limits,
        )

        transaction_controls.additional_properties = d
        return transaction_controls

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
