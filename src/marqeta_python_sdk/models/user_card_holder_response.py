from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_card_holder_response_gender import UserCardHolderResponseGender
from ..models.user_card_holder_response_status import UserCardHolderResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authentication import Authentication
    from ..models.identification_response_model import IdentificationResponseModel
    from ..models.user_card_holder_response_metadata import UserCardHolderResponseMetadata


T = TypeVar("T", bound="UserCardHolderResponse")


@_attrs_define
class UserCardHolderResponse:
    """Contains information about a cardholder.

    Attributes:
        created_time (datetime.datetime): Date and time when the resource was created, in UTC.
        last_modified_time (datetime.datetime): Date and time when the resource was last updated, in UTC.
        account_holder_group_token (str | Unset): Associates the specified account holder group with the cardholder.
        active (bool | Unset): Specifies if the cardholder is in the `ACTIVE` state on the Marqeta platform. Default:
            False.
        address1 (str | Unset): Cardholder's address.
        address2 (str | Unset): Additional address information for the cardholder.
        authentication (Authentication | Unset): Contains the cardholder's email address and password information.
        birth_date (str | Unset): Cardholder's date of birth.
        birth_place (str | Unset): Country where the cardholder was born.
        business_token (str | Unset): Unique identifier of the business resource.
        city (str | Unset): City where the cardholder resides.
        company (str | Unset): Company name.
        corporate_card_holder (bool | Unset): Specifies if the cardholder holds a corporate card. Default: False.
        country (str | Unset): Country where the cardholder resides.
        email (str | Unset): Valid email address of the cardholder.
        first_name (str | Unset): Cardholder's first name.
        gender (UserCardHolderResponseGender | Unset): Gender of the cardholder.
        honorific (str | Unset): Cardholder's title or prefix: Dr., Miss, Mr., Ms., and so on.
        id_card_expiration_date (str | Unset): Expiration date of the cardholder's identification.
        id_card_number (str | Unset): Cardholder's identification card number.
        identifications (list[IdentificationResponseModel] | Unset): One or more objects containing identifications
            associated with the cardholder.
        ip_address (str | Unset): Cardholder's IP address.
        last_name (str | Unset): Cardholder's last name.
        metadata (UserCardHolderResponseMetadata | Unset): Associates any additional metadata you provide with the
            cardholder.
        middle_name (str | Unset): Cardholder's middle name.
        nationality (str | Unset): Cardholder's nationality.
        notes (str | Unset): Any additional information pertaining to the cardholder.
        parent_token (str | Unset): Unique identifier of the parent user or business resource.
        passport_expiration_date (str | Unset): Expiration date of the cardholder's passport.
        passport_number (str | Unset): Cardholder's passport number.
        password (str | Unset): Password to the cardholder's user account on the Marqeta platform.
        phone (str | Unset): Cardholder's telephone number.
        postal_code (str | Unset): Postal code of the cardholder's address.
        ssn (str | Unset): Cardholder's Social Security Number (SSN).
        state (str | Unset): State or province where the cardholder resides.
        status (UserCardHolderResponseStatus | Unset): Specifies the status of the cardholder on the Marqeta platform.
        title (str | Unset): Professional title of the cardholder, such as Chief Comptroller.
        token (str | Unset): Unique identifier of the cardholder.
        uses_parent_account (bool | Unset): Indicates whether the child shares balances with the parent (`true`), or the
            child's balances are independent of the parent (`false`). Default: False.
        zip_ (str | Unset): United States ZIP code of the cardholder's address.
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    account_holder_group_token: str | Unset = UNSET
    active: bool | Unset = False
    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    authentication: Authentication | Unset = UNSET
    birth_date: str | Unset = UNSET
    birth_place: str | Unset = UNSET
    business_token: str | Unset = UNSET
    city: str | Unset = UNSET
    company: str | Unset = UNSET
    corporate_card_holder: bool | Unset = False
    country: str | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    gender: UserCardHolderResponseGender | Unset = UNSET
    honorific: str | Unset = UNSET
    id_card_expiration_date: str | Unset = UNSET
    id_card_number: str | Unset = UNSET
    identifications: list[IdentificationResponseModel] | Unset = UNSET
    ip_address: str | Unset = UNSET
    last_name: str | Unset = UNSET
    metadata: UserCardHolderResponseMetadata | Unset = UNSET
    middle_name: str | Unset = UNSET
    nationality: str | Unset = UNSET
    notes: str | Unset = UNSET
    parent_token: str | Unset = UNSET
    passport_expiration_date: str | Unset = UNSET
    passport_number: str | Unset = UNSET
    password: str | Unset = UNSET
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    ssn: str | Unset = UNSET
    state: str | Unset = UNSET
    status: UserCardHolderResponseStatus | Unset = UNSET
    title: str | Unset = UNSET
    token: str | Unset = UNSET
    uses_parent_account: bool | Unset = False
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        account_holder_group_token = self.account_holder_group_token

        active = self.active

        address1 = self.address1

        address2 = self.address2

        authentication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authentication, Unset):
            authentication = self.authentication.to_dict()

        birth_date = self.birth_date

        birth_place = self.birth_place

        business_token = self.business_token

        city = self.city

        company = self.company

        corporate_card_holder = self.corporate_card_holder

        country = self.country

        email = self.email

        first_name = self.first_name

        gender: str | Unset = UNSET
        if not isinstance(self.gender, Unset):
            gender = self.gender.value

        honorific = self.honorific

        id_card_expiration_date = self.id_card_expiration_date

        id_card_number = self.id_card_number

        identifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifications, Unset):
            identifications = []
            for identifications_item_data in self.identifications:
                identifications_item = identifications_item_data.to_dict()
                identifications.append(identifications_item)

        ip_address = self.ip_address

        last_name = self.last_name

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        middle_name = self.middle_name

        nationality = self.nationality

        notes = self.notes

        parent_token = self.parent_token

        passport_expiration_date = self.passport_expiration_date

        passport_number = self.passport_number

        password = self.password

        phone = self.phone

        postal_code = self.postal_code

        ssn = self.ssn

        state = self.state

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        title = self.title

        token = self.token

        uses_parent_account = self.uses_parent_account

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if account_holder_group_token is not UNSET:
            field_dict["account_holder_group_token"] = account_holder_group_token
        if active is not UNSET:
            field_dict["active"] = active
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if authentication is not UNSET:
            field_dict["authentication"] = authentication
        if birth_date is not UNSET:
            field_dict["birth_date"] = birth_date
        if birth_place is not UNSET:
            field_dict["birth_place"] = birth_place
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if city is not UNSET:
            field_dict["city"] = city
        if company is not UNSET:
            field_dict["company"] = company
        if corporate_card_holder is not UNSET:
            field_dict["corporate_card_holder"] = corporate_card_holder
        if country is not UNSET:
            field_dict["country"] = country
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if gender is not UNSET:
            field_dict["gender"] = gender
        if honorific is not UNSET:
            field_dict["honorific"] = honorific
        if id_card_expiration_date is not UNSET:
            field_dict["id_card_expiration_date"] = id_card_expiration_date
        if id_card_number is not UNSET:
            field_dict["id_card_number"] = id_card_number
        if identifications is not UNSET:
            field_dict["identifications"] = identifications
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if notes is not UNSET:
            field_dict["notes"] = notes
        if parent_token is not UNSET:
            field_dict["parent_token"] = parent_token
        if passport_expiration_date is not UNSET:
            field_dict["passport_expiration_date"] = passport_expiration_date
        if passport_number is not UNSET:
            field_dict["passport_number"] = passport_number
        if password is not UNSET:
            field_dict["password"] = password
        if phone is not UNSET:
            field_dict["phone"] = phone
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if ssn is not UNSET:
            field_dict["ssn"] = ssn
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status
        if title is not UNSET:
            field_dict["title"] = title
        if token is not UNSET:
            field_dict["token"] = token
        if uses_parent_account is not UNSET:
            field_dict["uses_parent_account"] = uses_parent_account
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authentication import Authentication
        from ..models.identification_response_model import IdentificationResponseModel
        from ..models.user_card_holder_response_metadata import UserCardHolderResponseMetadata

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        account_holder_group_token = d.pop("account_holder_group_token", UNSET)

        active = d.pop("active", UNSET)

        address1 = d.pop("address1", UNSET)

        address2 = d.pop("address2", UNSET)

        _authentication = d.pop("authentication", UNSET)
        authentication: Authentication | Unset
        if isinstance(_authentication, Unset):
            authentication = UNSET
        else:
            authentication = Authentication.from_dict(_authentication)

        birth_date = d.pop("birth_date", UNSET)

        birth_place = d.pop("birth_place", UNSET)

        business_token = d.pop("business_token", UNSET)

        city = d.pop("city", UNSET)

        company = d.pop("company", UNSET)

        corporate_card_holder = d.pop("corporate_card_holder", UNSET)

        country = d.pop("country", UNSET)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        _gender = d.pop("gender", UNSET)
        gender: UserCardHolderResponseGender | Unset
        if isinstance(_gender, Unset):
            gender = UNSET
        else:
            gender = UserCardHolderResponseGender(_gender)

        honorific = d.pop("honorific", UNSET)

        id_card_expiration_date = d.pop("id_card_expiration_date", UNSET)

        id_card_number = d.pop("id_card_number", UNSET)

        _identifications = d.pop("identifications", UNSET)
        identifications: list[IdentificationResponseModel] | Unset = UNSET
        if _identifications is not UNSET:
            identifications = []
            for identifications_item_data in _identifications:
                identifications_item = IdentificationResponseModel.from_dict(identifications_item_data)

                identifications.append(identifications_item)

        ip_address = d.pop("ip_address", UNSET)

        last_name = d.pop("last_name", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: UserCardHolderResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UserCardHolderResponseMetadata.from_dict(_metadata)

        middle_name = d.pop("middle_name", UNSET)

        nationality = d.pop("nationality", UNSET)

        notes = d.pop("notes", UNSET)

        parent_token = d.pop("parent_token", UNSET)

        passport_expiration_date = d.pop("passport_expiration_date", UNSET)

        passport_number = d.pop("passport_number", UNSET)

        password = d.pop("password", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        ssn = d.pop("ssn", UNSET)

        state = d.pop("state", UNSET)

        _status = d.pop("status", UNSET)
        status: UserCardHolderResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = UserCardHolderResponseStatus(_status)

        title = d.pop("title", UNSET)

        token = d.pop("token", UNSET)

        uses_parent_account = d.pop("uses_parent_account", UNSET)

        zip_ = d.pop("zip", UNSET)

        user_card_holder_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            account_holder_group_token=account_holder_group_token,
            active=active,
            address1=address1,
            address2=address2,
            authentication=authentication,
            birth_date=birth_date,
            birth_place=birth_place,
            business_token=business_token,
            city=city,
            company=company,
            corporate_card_holder=corporate_card_holder,
            country=country,
            email=email,
            first_name=first_name,
            gender=gender,
            honorific=honorific,
            id_card_expiration_date=id_card_expiration_date,
            id_card_number=id_card_number,
            identifications=identifications,
            ip_address=ip_address,
            last_name=last_name,
            metadata=metadata,
            middle_name=middle_name,
            nationality=nationality,
            notes=notes,
            parent_token=parent_token,
            passport_expiration_date=passport_expiration_date,
            passport_number=passport_number,
            password=password,
            phone=phone,
            postal_code=postal_code,
            ssn=ssn,
            state=state,
            status=status,
            title=title,
            token=token,
            uses_parent_account=uses_parent_account,
            zip_=zip_,
        )

        user_card_holder_response.additional_properties = d
        return user_card_holder_response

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
