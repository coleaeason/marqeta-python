from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.visa_click_to_pay_status_details_status import VisaClickToPayStatusDetailsStatus

if TYPE_CHECKING:
    from ..models.visa_click_to_pay_intent import VisaClickToPayIntent
    from ..models.visa_click_to_pay_status_details_error_details_item import VisaClickToPayStatusDetailsErrorDetailsItem


T = TypeVar("T", bound="VisaClickToPayStatusDetails")


@_attrs_define
class VisaClickToPayStatusDetails:
    """
    Attributes:
        error_details (list[VisaClickToPayStatusDetailsErrorDetailsItem]): Details of error occurred while executing the
            operation.
        intent (VisaClickToPayIntent): Intent of the Visa Click to Pay operation.
        status (VisaClickToPayStatusDetailsStatus): Status of the operation.
    """

    error_details: list[VisaClickToPayStatusDetailsErrorDetailsItem]
    intent: VisaClickToPayIntent
    status: VisaClickToPayStatusDetailsStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error_details = []
        for error_details_item_data in self.error_details:
            error_details_item = error_details_item_data.to_dict()
            error_details.append(error_details_item)

        intent = self.intent.to_dict()

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "errorDetails": error_details,
                "intent": intent,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visa_click_to_pay_intent import VisaClickToPayIntent
        from ..models.visa_click_to_pay_status_details_error_details_item import (
            VisaClickToPayStatusDetailsErrorDetailsItem,
        )

        d = dict(src_dict)
        error_details = []
        _error_details = d.pop("errorDetails")
        for error_details_item_data in _error_details:
            error_details_item = VisaClickToPayStatusDetailsErrorDetailsItem.from_dict(error_details_item_data)

            error_details.append(error_details_item)

        intent = VisaClickToPayIntent.from_dict(d.pop("intent"))

        status = VisaClickToPayStatusDetailsStatus(d.pop("status"))

        visa_click_to_pay_status_details = cls(
            error_details=error_details,
            intent=intent,
            status=status,
        )

        visa_click_to_pay_status_details.additional_properties = d
        return visa_click_to_pay_status_details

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
