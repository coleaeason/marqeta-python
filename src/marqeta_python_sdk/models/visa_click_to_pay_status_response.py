from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.visa_click_to_pay_status_response_status import VisaClickToPayStatusResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.visa_click_to_pay_status_details import VisaClickToPayStatusDetails
    from ..models.visa_click_to_pay_status_response_consumer_information import (
        VisaClickToPayStatusResponseConsumerInformation,
    )


T = TypeVar("T", bound="VisaClickToPayStatusResponse")


@_attrs_define
class VisaClickToPayStatusResponse:
    """Response containing the status of a Visa Click to Pay request.

    Attributes:
        status (VisaClickToPayStatusResponseStatus): Status of the operation.
        consumer_information (VisaClickToPayStatusResponseConsumerInformation | Unset): Consumer information.
        details (list[VisaClickToPayStatusDetails] | Unset): Additional status details of the operation.
    """

    status: VisaClickToPayStatusResponseStatus
    consumer_information: VisaClickToPayStatusResponseConsumerInformation | Unset = UNSET
    details: list[VisaClickToPayStatusDetails] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        consumer_information: dict[str, Any] | Unset = UNSET
        if not isinstance(self.consumer_information, Unset):
            consumer_information = self.consumer_information.to_dict()

        details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = []
            for details_item_data in self.details:
                details_item = details_item_data.to_dict()
                details.append(details_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if consumer_information is not UNSET:
            field_dict["consumerInformation"] = consumer_information
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visa_click_to_pay_status_details import VisaClickToPayStatusDetails
        from ..models.visa_click_to_pay_status_response_consumer_information import (
            VisaClickToPayStatusResponseConsumerInformation,
        )

        d = dict(src_dict)
        status = VisaClickToPayStatusResponseStatus(d.pop("status"))

        _consumer_information = d.pop("consumerInformation", UNSET)
        consumer_information: VisaClickToPayStatusResponseConsumerInformation | Unset
        if isinstance(_consumer_information, Unset):
            consumer_information = UNSET
        else:
            consumer_information = VisaClickToPayStatusResponseConsumerInformation.from_dict(_consumer_information)

        _details = d.pop("details", UNSET)
        details: list[VisaClickToPayStatusDetails] | Unset = UNSET
        if _details is not UNSET:
            details = []
            for details_item_data in _details:
                details_item = VisaClickToPayStatusDetails.from_dict(details_item_data)

                details.append(details_item)

        visa_click_to_pay_status_response = cls(
            status=status,
            consumer_information=consumer_information,
            details=details,
        )

        visa_click_to_pay_status_response.additional_properties = d
        return visa_click_to_pay_status_response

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
