from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.visa_click_to_pay_payment_instrument_status import VisaClickToPayPaymentInstrumentStatus
from ..models.visa_click_to_pay_payment_instrument_type import VisaClickToPayPaymentInstrumentType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.visa_click_to_pay_billing_address import VisaClickToPayBillingAddress
    from ..models.visa_click_to_pay_payment_instrument_token_details import VisaClickToPayPaymentInstrumentTokenDetails


T = TypeVar("T", bound="VisaClickToPayPaymentInstrument")


@_attrs_define
class VisaClickToPayPaymentInstrument:
    """Object containing details of payment instruments for Visa Click to Pay.

    Attributes:
        account_number (str | Unset): Masked account number of the payment instrument.
        billing_address (VisaClickToPayBillingAddress | Unset): Billing address for Visa Click to Pay.
        expiration_date (str | Unset): Date of the expiration in the format YYYY-MM.
        name_on_card (str | Unset): Name on the card.
        payment_account_reference (str | Unset): Reference of the payment account.
        status (VisaClickToPayPaymentInstrumentStatus | Unset): Status of the payment instrument.
        token_details (VisaClickToPayPaymentInstrumentTokenDetails | Unset):
        type_ (VisaClickToPayPaymentInstrumentType | Unset): Type of the payment instrument.
    """

    account_number: str | Unset = UNSET
    billing_address: VisaClickToPayBillingAddress | Unset = UNSET
    expiration_date: str | Unset = UNSET
    name_on_card: str | Unset = UNSET
    payment_account_reference: str | Unset = UNSET
    status: VisaClickToPayPaymentInstrumentStatus | Unset = UNSET
    token_details: VisaClickToPayPaymentInstrumentTokenDetails | Unset = UNSET
    type_: VisaClickToPayPaymentInstrumentType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_number = self.account_number

        billing_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_address, Unset):
            billing_address = self.billing_address.to_dict()

        expiration_date = self.expiration_date

        name_on_card = self.name_on_card

        payment_account_reference = self.payment_account_reference

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.token_details, Unset):
            token_details = self.token_details.to_dict()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_number is not UNSET:
            field_dict["accountNumber"] = account_number
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if expiration_date is not UNSET:
            field_dict["expirationDate"] = expiration_date
        if name_on_card is not UNSET:
            field_dict["nameOnCard"] = name_on_card
        if payment_account_reference is not UNSET:
            field_dict["paymentAccountReference"] = payment_account_reference
        if status is not UNSET:
            field_dict["status"] = status
        if token_details is not UNSET:
            field_dict["tokenDetails"] = token_details
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visa_click_to_pay_billing_address import VisaClickToPayBillingAddress
        from ..models.visa_click_to_pay_payment_instrument_token_details import (
            VisaClickToPayPaymentInstrumentTokenDetails,
        )

        d = dict(src_dict)
        account_number = d.pop("accountNumber", UNSET)

        _billing_address = d.pop("billingAddress", UNSET)
        billing_address: VisaClickToPayBillingAddress | Unset
        if isinstance(_billing_address, Unset):
            billing_address = UNSET
        else:
            billing_address = VisaClickToPayBillingAddress.from_dict(_billing_address)

        expiration_date = d.pop("expirationDate", UNSET)

        name_on_card = d.pop("nameOnCard", UNSET)

        payment_account_reference = d.pop("paymentAccountReference", UNSET)

        _status = d.pop("status", UNSET)
        status: VisaClickToPayPaymentInstrumentStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = VisaClickToPayPaymentInstrumentStatus(_status)

        _token_details = d.pop("tokenDetails", UNSET)
        token_details: VisaClickToPayPaymentInstrumentTokenDetails | Unset
        if isinstance(_token_details, Unset):
            token_details = UNSET
        else:
            token_details = VisaClickToPayPaymentInstrumentTokenDetails.from_dict(_token_details)

        _type_ = d.pop("type", UNSET)
        type_: VisaClickToPayPaymentInstrumentType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = VisaClickToPayPaymentInstrumentType(_type_)

        visa_click_to_pay_payment_instrument = cls(
            account_number=account_number,
            billing_address=billing_address,
            expiration_date=expiration_date,
            name_on_card=name_on_card,
            payment_account_reference=payment_account_reference,
            status=status,
            token_details=token_details,
            type_=type_,
        )

        visa_click_to_pay_payment_instrument.additional_properties = d
        return visa_click_to_pay_payment_instrument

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
