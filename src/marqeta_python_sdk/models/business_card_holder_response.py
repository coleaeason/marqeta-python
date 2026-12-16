from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_card_holder_response_status import BusinessCardHolderResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_response_model import AddressResponseModel
    from ..models.authentication import Authentication
    from ..models.beneficial_owner_response import BeneficialOwnerResponse
    from ..models.business_card_holder_response_metadata import BusinessCardHolderResponseMetadata
    from ..models.business_incorporation_response import BusinessIncorporationResponse
    from ..models.business_proprietor_response import BusinessProprietorResponse
    from ..models.identification_response_model import IdentificationResponseModel
    from ..models.primary_contact_info_model import PrimaryContactInfoModel


T = TypeVar("T", bound="BusinessCardHolderResponse")


@_attrs_define
class BusinessCardHolderResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        account_holder_group_token (str | Unset):
        active (bool | Unset): default = true Default: False.
        attestation_consent (bool | Unset):  Default: False.
        attestation_date (datetime.datetime | Unset):
        attester_name (str | Unset):
        attester_title (str | Unset):
        authentication (Authentication | Unset): Contains the cardholder's email address and password information.
        beneficial_owner1 (BeneficialOwnerResponse | Unset):
        beneficial_owner2 (BeneficialOwnerResponse | Unset):
        beneficial_owner3 (BeneficialOwnerResponse | Unset):
        beneficial_owner4 (BeneficialOwnerResponse | Unset):
        business_name_dba (str | Unset):
        business_name_legal (str | Unset):
        business_type (str | Unset):
        date_established (datetime.datetime | Unset):
        duns_number (str | Unset):
        general_business_description (str | Unset):
        history (str | Unset):
        identifications (list[IdentificationResponseModel] | Unset):
        in_current_location_since (datetime.datetime | Unset):
        incorporation (BusinessIncorporationResponse | Unset):
        international_office_locations (str | Unset):
        ip_address (str | Unset):
        metadata (BusinessCardHolderResponseMetadata | Unset):
        notes (str | Unset):
        office_location (AddressResponseModel | Unset):
        password (str | Unset): Strong password required
        phone (str | Unset):
        primary_contact (PrimaryContactInfoModel | Unset):
        proprietor_is_beneficial_owner (bool | Unset):  Default: False.
        proprietor_or_officer (BusinessProprietorResponse | Unset):
        status (BusinessCardHolderResponseStatus | Unset):
        taxpayer_id (str | Unset):
        token (str | Unset):
        website (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    account_holder_group_token: str | Unset = UNSET
    active: bool | Unset = False
    attestation_consent: bool | Unset = False
    attestation_date: datetime.datetime | Unset = UNSET
    attester_name: str | Unset = UNSET
    attester_title: str | Unset = UNSET
    authentication: Authentication | Unset = UNSET
    beneficial_owner1: BeneficialOwnerResponse | Unset = UNSET
    beneficial_owner2: BeneficialOwnerResponse | Unset = UNSET
    beneficial_owner3: BeneficialOwnerResponse | Unset = UNSET
    beneficial_owner4: BeneficialOwnerResponse | Unset = UNSET
    business_name_dba: str | Unset = UNSET
    business_name_legal: str | Unset = UNSET
    business_type: str | Unset = UNSET
    date_established: datetime.datetime | Unset = UNSET
    duns_number: str | Unset = UNSET
    general_business_description: str | Unset = UNSET
    history: str | Unset = UNSET
    identifications: list[IdentificationResponseModel] | Unset = UNSET
    in_current_location_since: datetime.datetime | Unset = UNSET
    incorporation: BusinessIncorporationResponse | Unset = UNSET
    international_office_locations: str | Unset = UNSET
    ip_address: str | Unset = UNSET
    metadata: BusinessCardHolderResponseMetadata | Unset = UNSET
    notes: str | Unset = UNSET
    office_location: AddressResponseModel | Unset = UNSET
    password: str | Unset = UNSET
    phone: str | Unset = UNSET
    primary_contact: PrimaryContactInfoModel | Unset = UNSET
    proprietor_is_beneficial_owner: bool | Unset = False
    proprietor_or_officer: BusinessProprietorResponse | Unset = UNSET
    status: BusinessCardHolderResponseStatus | Unset = UNSET
    taxpayer_id: str | Unset = UNSET
    token: str | Unset = UNSET
    website: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        account_holder_group_token = self.account_holder_group_token

        active = self.active

        attestation_consent = self.attestation_consent

        attestation_date: str | Unset = UNSET
        if not isinstance(self.attestation_date, Unset):
            attestation_date = self.attestation_date.isoformat()

        attester_name = self.attester_name

        attester_title = self.attester_title

        authentication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authentication, Unset):
            authentication = self.authentication.to_dict()

        beneficial_owner1: dict[str, Any] | Unset = UNSET
        if not isinstance(self.beneficial_owner1, Unset):
            beneficial_owner1 = self.beneficial_owner1.to_dict()

        beneficial_owner2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.beneficial_owner2, Unset):
            beneficial_owner2 = self.beneficial_owner2.to_dict()

        beneficial_owner3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.beneficial_owner3, Unset):
            beneficial_owner3 = self.beneficial_owner3.to_dict()

        beneficial_owner4: dict[str, Any] | Unset = UNSET
        if not isinstance(self.beneficial_owner4, Unset):
            beneficial_owner4 = self.beneficial_owner4.to_dict()

        business_name_dba = self.business_name_dba

        business_name_legal = self.business_name_legal

        business_type = self.business_type

        date_established: str | Unset = UNSET
        if not isinstance(self.date_established, Unset):
            date_established = self.date_established.isoformat()

        duns_number = self.duns_number

        general_business_description = self.general_business_description

        history = self.history

        identifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifications, Unset):
            identifications = []
            for identifications_item_data in self.identifications:
                identifications_item = identifications_item_data.to_dict()
                identifications.append(identifications_item)

        in_current_location_since: str | Unset = UNSET
        if not isinstance(self.in_current_location_since, Unset):
            in_current_location_since = self.in_current_location_since.isoformat()

        incorporation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incorporation, Unset):
            incorporation = self.incorporation.to_dict()

        international_office_locations = self.international_office_locations

        ip_address = self.ip_address

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        notes = self.notes

        office_location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.office_location, Unset):
            office_location = self.office_location.to_dict()

        password = self.password

        phone = self.phone

        primary_contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.primary_contact, Unset):
            primary_contact = self.primary_contact.to_dict()

        proprietor_is_beneficial_owner = self.proprietor_is_beneficial_owner

        proprietor_or_officer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.proprietor_or_officer, Unset):
            proprietor_or_officer = self.proprietor_or_officer.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        taxpayer_id = self.taxpayer_id

        token = self.token

        website = self.website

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
        if attestation_consent is not UNSET:
            field_dict["attestation_consent"] = attestation_consent
        if attestation_date is not UNSET:
            field_dict["attestation_date"] = attestation_date
        if attester_name is not UNSET:
            field_dict["attester_name"] = attester_name
        if attester_title is not UNSET:
            field_dict["attester_title"] = attester_title
        if authentication is not UNSET:
            field_dict["authentication"] = authentication
        if beneficial_owner1 is not UNSET:
            field_dict["beneficial_owner1"] = beneficial_owner1
        if beneficial_owner2 is not UNSET:
            field_dict["beneficial_owner2"] = beneficial_owner2
        if beneficial_owner3 is not UNSET:
            field_dict["beneficial_owner3"] = beneficial_owner3
        if beneficial_owner4 is not UNSET:
            field_dict["beneficial_owner4"] = beneficial_owner4
        if business_name_dba is not UNSET:
            field_dict["business_name_dba"] = business_name_dba
        if business_name_legal is not UNSET:
            field_dict["business_name_legal"] = business_name_legal
        if business_type is not UNSET:
            field_dict["business_type"] = business_type
        if date_established is not UNSET:
            field_dict["date_established"] = date_established
        if duns_number is not UNSET:
            field_dict["duns_number"] = duns_number
        if general_business_description is not UNSET:
            field_dict["general_business_description"] = general_business_description
        if history is not UNSET:
            field_dict["history"] = history
        if identifications is not UNSET:
            field_dict["identifications"] = identifications
        if in_current_location_since is not UNSET:
            field_dict["in_current_location_since"] = in_current_location_since
        if incorporation is not UNSET:
            field_dict["incorporation"] = incorporation
        if international_office_locations is not UNSET:
            field_dict["international_office_locations"] = international_office_locations
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if notes is not UNSET:
            field_dict["notes"] = notes
        if office_location is not UNSET:
            field_dict["office_location"] = office_location
        if password is not UNSET:
            field_dict["password"] = password
        if phone is not UNSET:
            field_dict["phone"] = phone
        if primary_contact is not UNSET:
            field_dict["primary_contact"] = primary_contact
        if proprietor_is_beneficial_owner is not UNSET:
            field_dict["proprietor_is_beneficial_owner"] = proprietor_is_beneficial_owner
        if proprietor_or_officer is not UNSET:
            field_dict["proprietor_or_officer"] = proprietor_or_officer
        if status is not UNSET:
            field_dict["status"] = status
        if taxpayer_id is not UNSET:
            field_dict["taxpayer_id"] = taxpayer_id
        if token is not UNSET:
            field_dict["token"] = token
        if website is not UNSET:
            field_dict["website"] = website

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_response_model import AddressResponseModel
        from ..models.authentication import Authentication
        from ..models.beneficial_owner_response import BeneficialOwnerResponse
        from ..models.business_card_holder_response_metadata import BusinessCardHolderResponseMetadata
        from ..models.business_incorporation_response import BusinessIncorporationResponse
        from ..models.business_proprietor_response import BusinessProprietorResponse
        from ..models.identification_response_model import IdentificationResponseModel
        from ..models.primary_contact_info_model import PrimaryContactInfoModel

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        account_holder_group_token = d.pop("account_holder_group_token", UNSET)

        active = d.pop("active", UNSET)

        attestation_consent = d.pop("attestation_consent", UNSET)

        _attestation_date = d.pop("attestation_date", UNSET)
        attestation_date: datetime.datetime | Unset
        if isinstance(_attestation_date, Unset):
            attestation_date = UNSET
        else:
            attestation_date = datetime.datetime.fromisoformat(_attestation_date)

        attester_name = d.pop("attester_name", UNSET)

        attester_title = d.pop("attester_title", UNSET)

        _authentication = d.pop("authentication", UNSET)
        authentication: Authentication | Unset
        if isinstance(_authentication, Unset):
            authentication = UNSET
        else:
            authentication = Authentication.from_dict(_authentication)

        _beneficial_owner1 = d.pop("beneficial_owner1", UNSET)
        beneficial_owner1: BeneficialOwnerResponse | Unset
        if isinstance(_beneficial_owner1, Unset):
            beneficial_owner1 = UNSET
        else:
            beneficial_owner1 = BeneficialOwnerResponse.from_dict(_beneficial_owner1)

        _beneficial_owner2 = d.pop("beneficial_owner2", UNSET)
        beneficial_owner2: BeneficialOwnerResponse | Unset
        if isinstance(_beneficial_owner2, Unset):
            beneficial_owner2 = UNSET
        else:
            beneficial_owner2 = BeneficialOwnerResponse.from_dict(_beneficial_owner2)

        _beneficial_owner3 = d.pop("beneficial_owner3", UNSET)
        beneficial_owner3: BeneficialOwnerResponse | Unset
        if isinstance(_beneficial_owner3, Unset):
            beneficial_owner3 = UNSET
        else:
            beneficial_owner3 = BeneficialOwnerResponse.from_dict(_beneficial_owner3)

        _beneficial_owner4 = d.pop("beneficial_owner4", UNSET)
        beneficial_owner4: BeneficialOwnerResponse | Unset
        if isinstance(_beneficial_owner4, Unset):
            beneficial_owner4 = UNSET
        else:
            beneficial_owner4 = BeneficialOwnerResponse.from_dict(_beneficial_owner4)

        business_name_dba = d.pop("business_name_dba", UNSET)

        business_name_legal = d.pop("business_name_legal", UNSET)

        business_type = d.pop("business_type", UNSET)

        _date_established = d.pop("date_established", UNSET)
        date_established: datetime.datetime | Unset
        if isinstance(_date_established, Unset):
            date_established = UNSET
        else:
            date_established = datetime.datetime.fromisoformat(_date_established)

        duns_number = d.pop("duns_number", UNSET)

        general_business_description = d.pop("general_business_description", UNSET)

        history = d.pop("history", UNSET)

        _identifications = d.pop("identifications", UNSET)
        identifications: list[IdentificationResponseModel] | Unset = UNSET
        if _identifications is not UNSET:
            identifications = []
            for identifications_item_data in _identifications:
                identifications_item = IdentificationResponseModel.from_dict(identifications_item_data)

                identifications.append(identifications_item)

        _in_current_location_since = d.pop("in_current_location_since", UNSET)
        in_current_location_since: datetime.datetime | Unset
        if isinstance(_in_current_location_since, Unset):
            in_current_location_since = UNSET
        else:
            in_current_location_since = datetime.datetime.fromisoformat(_in_current_location_since)

        _incorporation = d.pop("incorporation", UNSET)
        incorporation: BusinessIncorporationResponse | Unset
        if isinstance(_incorporation, Unset):
            incorporation = UNSET
        else:
            incorporation = BusinessIncorporationResponse.from_dict(_incorporation)

        international_office_locations = d.pop("international_office_locations", UNSET)

        ip_address = d.pop("ip_address", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: BusinessCardHolderResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = BusinessCardHolderResponseMetadata.from_dict(_metadata)

        notes = d.pop("notes", UNSET)

        _office_location = d.pop("office_location", UNSET)
        office_location: AddressResponseModel | Unset
        if isinstance(_office_location, Unset):
            office_location = UNSET
        else:
            office_location = AddressResponseModel.from_dict(_office_location)

        password = d.pop("password", UNSET)

        phone = d.pop("phone", UNSET)

        _primary_contact = d.pop("primary_contact", UNSET)
        primary_contact: PrimaryContactInfoModel | Unset
        if isinstance(_primary_contact, Unset):
            primary_contact = UNSET
        else:
            primary_contact = PrimaryContactInfoModel.from_dict(_primary_contact)

        proprietor_is_beneficial_owner = d.pop("proprietor_is_beneficial_owner", UNSET)

        _proprietor_or_officer = d.pop("proprietor_or_officer", UNSET)
        proprietor_or_officer: BusinessProprietorResponse | Unset
        if isinstance(_proprietor_or_officer, Unset):
            proprietor_or_officer = UNSET
        else:
            proprietor_or_officer = BusinessProprietorResponse.from_dict(_proprietor_or_officer)

        _status = d.pop("status", UNSET)
        status: BusinessCardHolderResponseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BusinessCardHolderResponseStatus(_status)

        taxpayer_id = d.pop("taxpayer_id", UNSET)

        token = d.pop("token", UNSET)

        website = d.pop("website", UNSET)

        business_card_holder_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            account_holder_group_token=account_holder_group_token,
            active=active,
            attestation_consent=attestation_consent,
            attestation_date=attestation_date,
            attester_name=attester_name,
            attester_title=attester_title,
            authentication=authentication,
            beneficial_owner1=beneficial_owner1,
            beneficial_owner2=beneficial_owner2,
            beneficial_owner3=beneficial_owner3,
            beneficial_owner4=beneficial_owner4,
            business_name_dba=business_name_dba,
            business_name_legal=business_name_legal,
            business_type=business_type,
            date_established=date_established,
            duns_number=duns_number,
            general_business_description=general_business_description,
            history=history,
            identifications=identifications,
            in_current_location_since=in_current_location_since,
            incorporation=incorporation,
            international_office_locations=international_office_locations,
            ip_address=ip_address,
            metadata=metadata,
            notes=notes,
            office_location=office_location,
            password=password,
            phone=phone,
            primary_contact=primary_contact,
            proprietor_is_beneficial_owner=proprietor_is_beneficial_owner,
            proprietor_or_officer=proprietor_or_officer,
            status=status,
            taxpayer_id=taxpayer_id,
            token=token,
            website=website,
        )

        business_card_holder_response.additional_properties = d
        return business_card_holder_response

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
