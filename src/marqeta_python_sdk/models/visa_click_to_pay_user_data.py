from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.visa_click_to_pay_consumer_information import VisaClickToPayConsumerInformation
    from ..models.visa_click_to_pay_intent import VisaClickToPayIntent
    from ..models.visa_click_to_pay_payment_instrument import VisaClickToPayPaymentInstrument


T = TypeVar("T", bound="VisaClickToPayUserData")


@_attrs_define
class VisaClickToPayUserData:
    """Object containing user data.

    Attributes:
        consumer_information (VisaClickToPayConsumerInformation): Object containing cardholder details for Visa Click to
            Pay operation.
        intent (VisaClickToPayIntent): Intent of the Visa Click to Pay operation.
        payment_instruments (list[VisaClickToPayPaymentInstrument]): Array of objects containing details of payment
            instruments for Visa Click to Pay.
    """

    consumer_information: VisaClickToPayConsumerInformation
    intent: VisaClickToPayIntent
    payment_instruments: list[VisaClickToPayPaymentInstrument]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        consumer_information = self.consumer_information.to_dict()

        intent = self.intent.to_dict()

        payment_instruments = []
        for payment_instruments_item_data in self.payment_instruments:
            payment_instruments_item = payment_instruments_item_data.to_dict()
            payment_instruments.append(payment_instruments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "consumerInformation": consumer_information,
                "intent": intent,
                "paymentInstruments": payment_instruments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visa_click_to_pay_consumer_information import VisaClickToPayConsumerInformation
        from ..models.visa_click_to_pay_intent import VisaClickToPayIntent
        from ..models.visa_click_to_pay_payment_instrument import VisaClickToPayPaymentInstrument

        d = dict(src_dict)
        consumer_information = VisaClickToPayConsumerInformation.from_dict(d.pop("consumerInformation"))

        intent = VisaClickToPayIntent.from_dict(d.pop("intent"))

        payment_instruments = []
        _payment_instruments = d.pop("paymentInstruments")
        for payment_instruments_item_data in _payment_instruments:
            payment_instruments_item = VisaClickToPayPaymentInstrument.from_dict(payment_instruments_item_data)

            payment_instruments.append(payment_instruments_item)

        visa_click_to_pay_user_data = cls(
            consumer_information=consumer_information,
            intent=intent,
            payment_instruments=payment_instruments,
        )

        visa_click_to_pay_user_data.additional_properties = d
        return visa_click_to_pay_user_data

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
