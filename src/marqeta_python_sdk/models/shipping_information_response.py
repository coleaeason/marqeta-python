from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.shipping_information_response_method import ShippingInformationResponseMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fulfillment_address_response import FulfillmentAddressResponse


T = TypeVar("T", bound="ShippingInformationResponse")


@_attrs_define
class ShippingInformationResponse:
    """Specifies shipping details for the order.

    This object is returned if it exists in the resource.

        Attributes:
            care_of_line (str | Unset): Specifies the value of the care of (C/O) line on the mailing carrier.

                This field is returned if it exists in the resource.
            method (ShippingInformationResponseMethod | Unset): Specifies the shipping service.

                This field is returned if it exists in the resource.
            recipient_address (FulfillmentAddressResponse | Unset): Specifies a fulfillment shipping or return address.
            return_address (FulfillmentAddressResponse | Unset): Specifies a fulfillment shipping or return address.
    """

    care_of_line: str | Unset = UNSET
    method: ShippingInformationResponseMethod | Unset = UNSET
    recipient_address: FulfillmentAddressResponse | Unset = UNSET
    return_address: FulfillmentAddressResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        care_of_line = self.care_of_line

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method.value

        recipient_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipient_address, Unset):
            recipient_address = self.recipient_address.to_dict()

        return_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_address, Unset):
            return_address = self.return_address.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if care_of_line is not UNSET:
            field_dict["care_of_line"] = care_of_line
        if method is not UNSET:
            field_dict["method"] = method
        if recipient_address is not UNSET:
            field_dict["recipient_address"] = recipient_address
        if return_address is not UNSET:
            field_dict["return_address"] = return_address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fulfillment_address_response import FulfillmentAddressResponse

        d = dict(src_dict)
        care_of_line = d.pop("care_of_line", UNSET)

        _method = d.pop("method", UNSET)
        method: ShippingInformationResponseMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = ShippingInformationResponseMethod(_method)

        _recipient_address = d.pop("recipient_address", UNSET)
        recipient_address: FulfillmentAddressResponse | Unset
        if isinstance(_recipient_address, Unset):
            recipient_address = UNSET
        else:
            recipient_address = FulfillmentAddressResponse.from_dict(_recipient_address)

        _return_address = d.pop("return_address", UNSET)
        return_address: FulfillmentAddressResponse | Unset
        if isinstance(_return_address, Unset):
            return_address = UNSET
        else:
            return_address = FulfillmentAddressResponse.from_dict(_return_address)

        shipping_information_response = cls(
            care_of_line=care_of_line,
            method=method,
            recipient_address=recipient_address,
            return_address=return_address,
        )

        shipping_information_response.additional_properties = d
        return shipping_information_response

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
