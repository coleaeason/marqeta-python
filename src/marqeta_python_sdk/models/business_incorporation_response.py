from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_incorporation_response_incorporation_type import BusinessIncorporationResponseIncorporationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_response_model import AddressResponseModel


T = TypeVar("T", bound="BusinessIncorporationResponse")


@_attrs_define
class BusinessIncorporationResponse:
    """
    Attributes:
        address_registered_under (AddressResponseModel | Unset):
        incorporation_type (BusinessIncorporationResponseIncorporationType | Unset):
        is_public (bool | Unset):  Default: False.
        is_regulated_entity (bool | Unset):
        name_registered_under (str | Unset):
        state_of_incorporation (str | Unset):
        stock_symbol (str | Unset):
    """

    address_registered_under: AddressResponseModel | Unset = UNSET
    incorporation_type: BusinessIncorporationResponseIncorporationType | Unset = UNSET
    is_public: bool | Unset = False
    is_regulated_entity: bool | Unset = UNSET
    name_registered_under: str | Unset = UNSET
    state_of_incorporation: str | Unset = UNSET
    stock_symbol: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_registered_under: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_registered_under, Unset):
            address_registered_under = self.address_registered_under.to_dict()

        incorporation_type: str | Unset = UNSET
        if not isinstance(self.incorporation_type, Unset):
            incorporation_type = self.incorporation_type.value

        is_public = self.is_public

        is_regulated_entity = self.is_regulated_entity

        name_registered_under = self.name_registered_under

        state_of_incorporation = self.state_of_incorporation

        stock_symbol = self.stock_symbol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address_registered_under is not UNSET:
            field_dict["address_registered_under"] = address_registered_under
        if incorporation_type is not UNSET:
            field_dict["incorporation_type"] = incorporation_type
        if is_public is not UNSET:
            field_dict["is_public"] = is_public
        if is_regulated_entity is not UNSET:
            field_dict["is_regulated_entity"] = is_regulated_entity
        if name_registered_under is not UNSET:
            field_dict["name_registered_under"] = name_registered_under
        if state_of_incorporation is not UNSET:
            field_dict["state_of_incorporation"] = state_of_incorporation
        if stock_symbol is not UNSET:
            field_dict["stock_symbol"] = stock_symbol

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_response_model import AddressResponseModel

        d = dict(src_dict)
        _address_registered_under = d.pop("address_registered_under", UNSET)
        address_registered_under: AddressResponseModel | Unset
        if isinstance(_address_registered_under, Unset):
            address_registered_under = UNSET
        else:
            address_registered_under = AddressResponseModel.from_dict(_address_registered_under)

        _incorporation_type = d.pop("incorporation_type", UNSET)
        incorporation_type: BusinessIncorporationResponseIncorporationType | Unset
        if isinstance(_incorporation_type, Unset):
            incorporation_type = UNSET
        else:
            incorporation_type = BusinessIncorporationResponseIncorporationType(_incorporation_type)

        is_public = d.pop("is_public", UNSET)

        is_regulated_entity = d.pop("is_regulated_entity", UNSET)

        name_registered_under = d.pop("name_registered_under", UNSET)

        state_of_incorporation = d.pop("state_of_incorporation", UNSET)

        stock_symbol = d.pop("stock_symbol", UNSET)

        business_incorporation_response = cls(
            address_registered_under=address_registered_under,
            incorporation_type=incorporation_type,
            is_public=is_public,
            is_regulated_entity=is_regulated_entity,
            name_registered_under=name_registered_under,
            state_of_incorporation=state_of_incorporation,
            stock_symbol=stock_symbol,
        )

        business_incorporation_response.additional_properties = d
        return business_incorporation_response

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
