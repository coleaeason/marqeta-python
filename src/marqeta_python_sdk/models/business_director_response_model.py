from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_response_model import AddressResponseModel
    from ..models.identification_response_model import IdentificationResponseModel


T = TypeVar("T", bound="BusinessDirectorResponseModel")


@_attrs_define
class BusinessDirectorResponseModel:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        active (bool | Unset):
        address (AddressResponseModel | Unset):
        birth_date (str | Unset):
        email (str | Unset):
        first_name (str | Unset):
        identifications (list[IdentificationResponseModel] | Unset):
        last_name (str | Unset):
        middle_name (str | Unset):
        nationality (str | Unset):
        phone (str | Unset):
        place_of_birth (str | Unset):
        title (str | Unset):
        token (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    active: bool | Unset = UNSET
    address: AddressResponseModel | Unset = UNSET
    birth_date: str | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    identifications: list[IdentificationResponseModel] | Unset = UNSET
    last_name: str | Unset = UNSET
    middle_name: str | Unset = UNSET
    nationality: str | Unset = UNSET
    phone: str | Unset = UNSET
    place_of_birth: str | Unset = UNSET
    title: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        active = self.active

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        birth_date = self.birth_date

        email = self.email

        first_name = self.first_name

        identifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifications, Unset):
            identifications = []
            for identifications_item_data in self.identifications:
                identifications_item = identifications_item_data.to_dict()
                identifications.append(identifications_item)

        last_name = self.last_name

        middle_name = self.middle_name

        nationality = self.nationality

        phone = self.phone

        place_of_birth = self.place_of_birth

        title = self.title

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if address is not UNSET:
            field_dict["address"] = address
        if birth_date is not UNSET:
            field_dict["birth_date"] = birth_date
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if identifications is not UNSET:
            field_dict["identifications"] = identifications
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if phone is not UNSET:
            field_dict["phone"] = phone
        if place_of_birth is not UNSET:
            field_dict["place_of_birth"] = place_of_birth
        if title is not UNSET:
            field_dict["title"] = title
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_response_model import AddressResponseModel
        from ..models.identification_response_model import IdentificationResponseModel

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        active = d.pop("active", UNSET)

        _address = d.pop("address", UNSET)
        address: AddressResponseModel | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = AddressResponseModel.from_dict(_address)

        birth_date = d.pop("birth_date", UNSET)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        _identifications = d.pop("identifications", UNSET)
        identifications: list[IdentificationResponseModel] | Unset = UNSET
        if _identifications is not UNSET:
            identifications = []
            for identifications_item_data in _identifications:
                identifications_item = IdentificationResponseModel.from_dict(identifications_item_data)

                identifications.append(identifications_item)

        last_name = d.pop("last_name", UNSET)

        middle_name = d.pop("middle_name", UNSET)

        nationality = d.pop("nationality", UNSET)

        phone = d.pop("phone", UNSET)

        place_of_birth = d.pop("place_of_birth", UNSET)

        title = d.pop("title", UNSET)

        token = d.pop("token", UNSET)

        business_director_response_model = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            active=active,
            address=address,
            birth_date=birth_date,
            email=email,
            first_name=first_name,
            identifications=identifications,
            last_name=last_name,
            middle_name=middle_name,
            nationality=nationality,
            phone=phone,
            place_of_birth=place_of_birth,
            title=title,
            token=token,
        )

        business_director_response_model.additional_properties = d
        return business_director_response_model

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
