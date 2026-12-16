from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.media_content import MediaContent


T = TypeVar("T", bound="ClickToPayCheckEligibilityResponse")


@_attrs_define
class ClickToPayCheckEligibilityResponse:
    """
    Attributes:
        image_assets (list[MediaContent] | Unset): List of image assets for the Click to Pay logo if `include_asset` is
            set to `true` in the request.
        is_eligible (bool | Unset): Indicates whether the `bin_prefix` is eligible for Click to Pay.

            * `true`: The `bin_prefix` is eligible for Click to Pay.
            * `false`: The `bin_prefix` is not eligible for Click to Pay. Default: False.
    """

    image_assets: list[MediaContent] | Unset = UNSET
    is_eligible: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        image_assets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.image_assets, Unset):
            image_assets = []
            for image_assets_item_data in self.image_assets:
                image_assets_item = image_assets_item_data.to_dict()
                image_assets.append(image_assets_item)

        is_eligible = self.is_eligible

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if image_assets is not UNSET:
            field_dict["image_assets"] = image_assets
        if is_eligible is not UNSET:
            field_dict["is_eligible"] = is_eligible

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.media_content import MediaContent

        d = dict(src_dict)
        _image_assets = d.pop("image_assets", UNSET)
        image_assets: list[MediaContent] | Unset = UNSET
        if _image_assets is not UNSET:
            image_assets = []
            for image_assets_item_data in _image_assets:
                image_assets_item = MediaContent.from_dict(image_assets_item_data)

                image_assets.append(image_assets_item)

        is_eligible = d.pop("is_eligible", UNSET)

        click_to_pay_check_eligibility_response = cls(
            image_assets=image_assets,
            is_eligible=is_eligible,
        )

        click_to_pay_check_eligibility_response.additional_properties = d
        return click_to_pay_check_eligibility_response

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
